import pytest

import numpy as np
import scipy

from indar.ema import lti

def test_lti_kernel_fit():
    rng = np.random.default_rng(54)
    N = 100
    n_rep = 8

    # Create random input data.
    X = rng.normal(0, 1, (n_rep, N))

    # Create a random kernel.
    true_kernel = rng.normal(0, 1, N)

    # Generate response data by convolving input with the kernel.
    y = scipy.signal.fftconvolve(
        X, true_kernel[np.newaxis, :], mode='full', axes=1)[:, :N]

    # Fit LTI model to recover the kernel.
    # atol/btol are residual tolerances; solution error ≈ κ(A)·atol.
    model = lti.LTIKernel(show=False, atol=1e-8, btol=1e-8)
    model.fit(X, y)
    # model.info_['conda'] gives lsmr's κ(A) estimate; solution error ≈ κ·atol.

    # Check that the estimated kernel is close to the true kernel (up to a sign).
    assert np.allclose(model.kernel_, true_kernel, rtol=1e-3, atol=1e-5)


def test_lti_warm_start():
    # Pulse inputs: short support → leakage negligible → H1 ≈ true solution.
    # warm_start feeds H1 as x0; LSMR needs far fewer iterations to converge.
    N, n_rep = 100, 2
    X = np.zeros((n_rep, N))
    X[0, 5:10] = 1.
    X[1, :3] = 1.
    true_kernel = np.exp(-0.1 * np.arange(N)) * np.cos(2 * np.pi * 0.1 * np.arange(N))
    y = scipy.signal.fftconvolve(X, true_kernel[np.newaxis, :], mode='full', axes=1)[:, :N]

    tol = 1e-6
    cold = lti.LTIKernel(warm_start=False, atol=tol, btol=tol).fit(X, y)
    warm = lti.LTIKernel(warm_start=True,  atol=tol, btol=tol).fit(X, y)

    # Warm start needs less than 1/3 the iterations of cold start.
    assert warm.info_['itn'] < cold.info_['itn'] / 3
    assert np.linalg.norm(warm.kernel_ - true_kernel) < 1e-4


def test_lti_mode_acceleration():
    # mode='a' must not penalize the jump at k=0, unlike mode='g'.
    # Acceleration IRFs have a large spike at t=0 (Dirac delta) then decay.
    rng = np.random.default_rng(54)
    N = 150
    n_rep = 10
    X = rng.normal(0, 1, (n_rep, N))

    # Kernel: large spike at t=0, smooth exponential decay afterward.
    true_kernel = np.zeros(N)
    true_kernel[0] = 10.0
    true_kernel[1:] = np.exp(-0.1 * np.arange(1, N))

    y = scipy.signal.fftconvolve(X, true_kernel[np.newaxis, :], mode='full', axes=1)[:, :N]

    beta = 1.0
    model_g = lti.LTIKernel(beta=beta, mode='g', atol=1e-10, btol=1e-10).fit(X, y)
    model_a = lti.LTIKernel(beta=beta, mode='a', atol=1e-10, btol=1e-10).fit(X, y)

    # mode='a' should recover the spike at t=0 much better than mode='g'.
    err_g = abs(model_g.kernel_[0] - true_kernel[0])
    err_a = abs(model_a.kernel_[0] - true_kernel[0])
    assert err_a < 0.1 * err_g

def test_lti_alpha_regularization():
    # Pulse input: only 5 nonzero samples → A is rank-deficient for alpha=0.
    # alpha=2 regularizes the null space and recovers the kernel below noise level.
    rng = np.random.default_rng(23)
    N, n_rep = 100, 1
    X = np.zeros((n_rep, N))
    X[0, 5:10] = 1.
    true_kernel = np.exp(-0.05 * np.arange(N)) * np.cos(2 * np.pi * 0.1 * np.arange(N))
    y = scipy.signal.fftconvolve(X, true_kernel[np.newaxis, :], mode='full', axes=1)[:, :N]
    noise = rng.normal(0, 0.2, y.shape)
    y += noise
    # noise level per sample
    err0 = np.linalg.norm(noise) / np.sqrt(N)

    tol = 1e-6
    no_reg = lti.LTIKernel(alpha=0., atol=tol, btol=tol).fit(X, y)
    reg = lti.LTIKernel(alpha=2., atol=tol, btol=tol).fit(X, y)

    err_no_reg = np.linalg.norm(no_reg.kernel_ - true_kernel) / np.sqrt(N)
    err_reg = np.linalg.norm(reg.kernel_ - true_kernel) / np.sqrt(N)
    assert err_reg < err_no_reg
    assert err_reg < err0


def test_lti_precondition():
    # Pulse inputs: short support → circulant approximation accurate → preconditioner effective.
    # At maxiter=60 (cold start), precondition=True converges; precondition=False does not.
    N, n_rep = 200, 2
    X = np.zeros((n_rep, N))
    X[0, 5:12] = 1.
    X[1, :5] = 1.
    true_kernel = (
        np.exp(-0.01 * np.arange(N))
        * np.cos(2 * np.pi * 0.1 * np.arange(N))
    )
    y = scipy.signal.fftconvolve(X, true_kernel[np.newaxis, :], mode='full', axes=1)[:, :N]

    kw = dict(maxiter=60, atol=1e-6, btol=1e-6)
    no_pre = lti.LTIKernel(precondition=False, warm_start=False, **kw).fit(X, y)
    pre    = lti.LTIKernel(precondition=True, warm_start=False, **kw).fit(X, y)
    pre_ws = lti.LTIKernel(precondition=True, warm_start=True, **kw).fit(X, y)

    err_no_pre = np.linalg.norm(no_pre.kernel_ - true_kernel)
    err_pre    = np.linalg.norm(pre.kernel_    - true_kernel)
    err_pre_ws = np.linalg.norm(pre_ws.kernel_ - true_kernel)

    # Preconditioner converges 5× more accurately than no preconditioner.
    assert err_pre < err_no_pre / 5
    # Preconditioned solution is close to the true kernel.
    assert err_pre < 1e-3
    # Combined precondition + warm_start also gives a small error.
    assert err_pre_ws < 1e-3