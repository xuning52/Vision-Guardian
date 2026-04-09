import cv2
import pyautogui
import time
from ultralytics import YOLO

# ================= config (配置) =================
MODEL_PATH = 'yolov8n.pt'
FACE_SIZE_THRESHOLD = 0.15
CHECK_INTERVAL_SECONDS = 60
MAX_RETRIES = 3  # 最大重试次数
# ================================================

def get_frame_with_retry(device_id=0, retries=MAX_RETRIES):
    """尝试获取摄像头画面，带有重试机制"""
    for i in range(retries):
        cap = cv2.VideoCapture(device_id)
        if not cap.isOpened():
            print(f"⚠️ [{time.strftime('%H:%M:%S')}] 尝试 {i+1}/{retries}: 摄像头被占用或未找到。")
            cap.release()
            time.sleep(2) # 等待 2 秒后重试
            continue
        
        # 给硬件一点预热时间
        time.sleep(0.5)
        success, frame = cap.read()
        cap.release() # 及时释放，避免长时间占用
        
        if success:
            return True, frame
        else:
            print(f"⚠️ [{time.strftime('%H:%M:%S')}] 尝试 {i+1}/{retries}: 画面读取失败。")
            time.sleep(1)
            
    return False, None

# 1. 加载模型
print("🚀 [守护程序] 正在启动...")
try:
    model = YOLO(MODEL_PATH)
    print(f"✅ 守护程序已就绪。间隔: {CHECK_INTERVAL_SECONDS}s")
except Exception as e:
    print(f"❌ 模型加载失败: {e}")
    exit()

while True:
    # 使用带重试的函数获取画面
    success, frame = get_frame_with_retry()
    
    if success:
        keep_awake = False
        # 分析画面 (只识别人 class=0)
        results = model(frame, classes=[0], conf=0.5, verbose=False)
        
        for r in results:
            for box in r.boxes:
                x, y, w, h = box.xywhn[0]
                area = w * h
                if area > FACE_SIZE_THRESHOLD:
                    keep_awake = True
                    print(f"🎯 [{time.strftime('%H:%M:%S')}] 检测到目标 (Area: {area:.2f})，正在保持唤醒...")
                    break
        
        if keep_awake:
            # 模拟按键重试系统计时器
            pyautogui.press('f15')
    else:
        print(f"🚨 [{time.strftime('%H:%M:%S')}] 错误：多次尝试后仍无法访问摄像头。请检查是否有其他程序（如 Zoom/微信）在使用。")

    # 进入下一轮等待
    time.sleep(CHECK_INTERVAL_SECONDS)