# Person cutouts for Editorial Poster: mediapipe multiclass segmenter + guided filter edge refine.
# usage: python3 cut.py j1 j3 j4   (reads assets/<name>.jpg, writes assets/<name>_cut.png)
import mediapipe as mp, numpy as np, cv2, sys
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
MODEL = 'image_segmenter_hair_face_body_clothes.tflite'  # selfie_multiclass_256x256 from mediapipe models
opts=vision.ImageSegmenterOptions(base_options=mpt.BaseOptions(model_asset_path=MODEL),output_category_mask=True,output_confidence_masks=True)
seg=vision.ImageSegmenter.create_from_options(opts)
for name in sys.argv[1:]:
    img=cv2.imread(f'assets/{name}.jpg'); rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    r=seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=rgb))
    bg=r.confidence_masks[0].numpy_view()
    m=cv2.resize((1-bg).astype(np.float32),(img.shape[1],img.shape[0]))
    gf=cv2.ximgproc.guidedFilter(img,m,8,1e-4)
    gf=np.clip((gf-0.3)/0.4,0,1)
    b=(gf>0.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(b)
    if n>1:
        k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); keep=(lab==k).astype(np.float32)
        keep=cv2.dilate(keep,np.ones((15,15)));gf=gf*keep
    cv2.imwrite(f'assets/{name}_cut.png',np.dstack([img,(gf*255).astype(np.uint8)]))
    print(name,'ok')
