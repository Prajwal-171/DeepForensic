import cv2
import numpy as np

def analyze_frequency_domain(image_path, output_spectrum_path=None):
    """
    Computes 2D Fast Fourier Transform (FFT) magnitude spectrum of an image.
    Generators like StyleGAN, Midjourney, and Stable Diffusion leave distinct
    high-frequency periodic grid artifacts in the frequency domain.
    """
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return {"fft_score": 0.0, "indicators": ["Unable to load image for FFT"]}

    # Compute 2D Discrete Fourier Transform
    dft = np.fft.fft2(img)
    dft_shift = np.fft.fftshift(dft)
    magnitude_spectrum = 20 * np.log(np.abs(dft_shift) + 1e-8)

    # Save spectrum visualization if path is provided
    if output_spectrum_path:
        norm_spectrum = cv2.normalize(magnitude_spectrum, None, 0, 255, cv2.NORM_MINMAX)
        norm_spectrum = np.uint8(norm_spectrum)
        colored_spectrum = cv2.applyColorMap(norm_spectrum, cv2.COLORMAP_JET)
        cv2.imwrite(output_spectrum_path, colored_spectrum)

    # Compute high frequency power ratio (outer ring vs center)
    h, w = magnitude_spectrum.shape
    cy, cx = h // 2, w // 2
    r_inner = min(h, w) // 8
    r_outer = min(h, w) // 3

    y, x = np.ogrid[:h, :w]
    dist_from_center = np.sqrt((x - cx)**2 + (y - cy)**2)

    center_mask = dist_from_center <= r_inner
    outer_mask = (dist_from_center > r_inner) & (dist_from_center <= r_outer)

    center_power = np.mean(magnitude_spectrum[center_mask])
    outer_power = np.mean(magnitude_spectrum[outer_mask])

    ratio = outer_power / (center_power + 1e-8)
    std_high_freq = np.std(magnitude_spectrum[outer_mask])

    indicators = []
    fft_score = 10.0  # Clean real baseline

    if ratio > 0.93:
        fft_score += 40.0
        indicators.append("Unusual high-frequency spectral energy distribution (Diffusion/GAN pattern)")
    if std_high_freq > 58.0:
        fft_score += 40.0
        indicators.append("Periodic spectral grid spikes detected (AI synthesis signature)")

    fft_score = max(0.0, min(100.0, round(fft_score, 1)))

    return {
        "fft_score": fft_score,
        "indicators": indicators,
        "spectral_ratio": round(float(ratio), 4),
        "high_freq_std": round(float(std_high_freq), 2)
    }
