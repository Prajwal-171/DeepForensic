import cv2, os

def sample_video(path, output_dir, every_n=15):
    os.makedirs(output_dir, exist_ok=True)
    cap = cv2.VideoCapture(path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    frame_no = 0
    frames = []
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if frame_no % every_n == 0:
            name = f"frame_{frame_no:06d}.jpg"
            out = os.path.join(output_dir, name)
            cv2.imwrite(out, frame)
            frames.append({
                "frame": frame_no,
                "timestamp": round(frame_no / fps, 2),
                "path": out
            })
        frame_no += 1
    cap.release()
    return {"fps": fps, "frame_count": frame_no, "samples": frames}
