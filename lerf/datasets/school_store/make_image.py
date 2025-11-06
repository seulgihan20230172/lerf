from PIL import Image
import os

base_dir = 'images'                # 원본 이미지 폴더
scales = [2, 4, 8]                 # 축소 배율 리스트

for s in scales:
    out_dir = f'images_{s}'        # 예: images_2, images_4, images_8
    os.makedirs(out_dir, exist_ok=True)

    # 1️⃣ 원본 폴더에서 이미지 불러와 축소 후 저장
    for fname in sorted(os.listdir(base_dir)):
        if fname.lower().endswith(('.jpg', '.png')):
            img = Image.open(os.path.join(base_dir, fname))
            new_w, new_h = img.width // s, img.height // s
            img_resized = img.resize((new_w, new_h))
            img_resized.save(os.path.join(out_dir, fname))

    # 2️⃣ 저장된 이미지 파일 이름을 frame_00001부터 순서대로 변경
    files = sorted([
        f for f in os.listdir(out_dir)
        if f.lower().endswith(('.jpg', '.png'))
    ])
    for idx, fname in enumerate(files, start=1):
        ext = os.path.splitext(fname)[1]           # 확장자 (.jpg, .png)
        new_name = f"frame_{idx:05d}{ext}"         # frame_00001.png 형식
        src = os.path.join(out_dir, fname)
        dst = os.path.join(out_dir, new_name)
        os.rename(src, dst)

    print(f"✅ {out_dir} 생성 완료 ({len(files)}개 이미지, 이름 일괄 변경 완료)")
