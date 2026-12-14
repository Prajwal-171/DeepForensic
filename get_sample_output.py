import urllib.request
import json
import io
from PIL import Image
import numpy as np

print("[*] Generating sample evidence for DeepForensic AI live analysis...")

# Create a sample test image
arr = np.random.randint(50, 200, (300, 300, 3), dtype=np.uint8)
img = Image.fromarray(arr)
buf = io.BytesIO()
img.save(buf, format='JPEG')
img_bytes = buf.getvalue()

boundary = '----WebKitFormBoundary7MA4YWxkTrZu0gW'
header = f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="sample_evidence_001.jpg"\r\nContent-Type: image/jpeg\r\n\r\n'
footer = f'\r\n--{boundary}--\r\n'
body = header.encode('utf-8') + img_bytes + footer.encode('utf-8')

req = urllib.request.Request(
    'http://127.0.0.1:8000/analyze',
    data=body,
    headers={'Content-Type': f'multipart/form-data; boundary={boundary}'}
)

with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode('utf-8'))
    print("\n==================================================================")
    print("                DEEPFORENSIC AI LIVE SYSTEM OUTPUT                ")
    print("==================================================================")
    print(f" Evidence ID        : {data['evidence_id']}")
    print(f" File Name          : {data['filename']}")
    print(f" File Type          : {data['file_type']}")
    print(f" Upload Timestamp   : {data['uploaded']}")
    print(f" SHA-256 Fingerprint: {data['sha256']}")
    print("------------------------------------------------------------------")
    print(f" Verdict            : {data['verdict']}")
    print(f" AI Score           : {data['score']}%")
    print(f" Confidence Score   : {data['confidence']}%")
    print(f" Status Message     : {data['status']}")
    print("------------------------------------------------------------------")
    print(" Forensic Indicators:")
    for ind in data['indicators']:
        print(f"   • {ind}")
    print("------------------------------------------------------------------")
    print(f" ELA Map URL        : http://127.0.0.1:8000{data.get('ela', 'N/A')}")
    print(f" 2D FFT Spectrum URL: http://127.0.0.1:8000{data.get('fft', 'N/A')}")
    print(f" Download PDF Report: http://127.0.0.1:8000{data['report']}")
    print("==================================================================\n")
