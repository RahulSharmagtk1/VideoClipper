import torch
import whisper
import moviepy
import streamlit
import cv2
import numpy

print('✅ PyTorch:', torch.__version__)
print('✅ CUDA Available:', torch.cuda.is_available())
print('✅ GPU:', torch.cuda.get_device_name(0))
print('✅ Whisper: Ready')
print('✅ MoviePy: Ready')
print('✅ Streamlit: Ready')
print('✅ OpenCV:', cv2.__version__)
print('✅ NumPy:', numpy.__version__)
print('')
print('🎉 ALL SYSTEMS GO!')