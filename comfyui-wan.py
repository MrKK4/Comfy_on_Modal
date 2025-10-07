import json
import subprocess
from pathlib import Path
import modal

#custom install of wanvideowrapper custom node for comfyui
def install_wanvideo_wrapper():
    # Clone WanVideo wrapper
    subprocess.run("git clone https://github.com/kijai/ComfyUI-WanVideoWrapper.git /root/comfy/ComfyUI/custom_nodes/ComfyUI-WanVideoWrapper", shell=True, check=True)
    # Install its requirements
    subprocess.run("pip install -r /root/comfy/ComfyUI/custom_nodes/ComfyUI-WanVideoWrapper/requirements.txt", shell=True, check=True)

#Downloading the models using aria2c
def download_with_aria2c():
    # Ensure ComfyUI is installed before proceeding
    subprocess.run("comfy --skip-prompt install --nvidia", shell=True, check=True)
    
    # Base directory for ComfyUI models
    base_dir = "/root/comfy/ComfyUI/models"

    # Ensure directories exist
    Path(f"{base_dir}/unet").mkdir(parents=True, exist_ok=True)
    Path(f"{base_dir}/vae").mkdir(parents=True, exist_ok=True)
    Path(f"{base_dir}/clip").mkdir(parents=True, exist_ok=True)
    Path(f"{base_dir}/loras").mkdir(parents=True, exist_ok=True)

    # URLs for the models with correct file extensions
    urls = {
        #to add new model insert names and urls in the same format
        # f"{base_dir}/vae/Wan2_1_VAE_bf16.safetensors": "https://huggingface.co/Kijai/WanVideo_comfy/resolve/main/Wan2_1_VAE_bf16.safetensors?download=true",
        # f"{base_dir}/vae/wan_2.2_vae.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/vae/wan2.2_vae.safetensors",
        f"{base_dir}/vae/wan_2.1_vae.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/vae/wan_2.1_vae.safetensors?download=true",
        # f"{base_dir}/clip/open-clip-xlm-roberta-large-vit-huge-14_visual_fp32.safetensors": "https://huggingface.co/Kijai/WanVideo_comfy/resolve/main/open-clip-xlm-roberta-large-vit-huge-14_visual_fp32.safetensors?download=true",
        # f"{base_dir}/clip/umt5-xxl-enc-fp8_e4m3fn.safetensors": "https://huggingface.co/Kijai/WanVideo_comfy/resolve/main/umt5-xxl-enc-fp8_e4m3fn.safetensors?download=true",
        # f"{base_dir}/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/
        f"{base_dir}/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors",
        f"{base_dir}/clip_vision/clip_vision_h.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/clip_vision/clip_vision_h.safetensors?download=true",
        # f"{base_dir}/unet/Wan2_1-I2V-14B-480P_fp8_e4m3fn.safetensors": "https://huggingface.co/Kijai/WanVideo_comfy/resolve/main/Wan2_1-I2V-14B-480P_fp8_e4m3fn.safetensors?download=true",
        # f"{base_dir}/unet/wan2.1_i2v_480p_14B_bf16.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/diffusion_models/wan2.1_i2v_480p_14B_bf16.safetensors?download=true",
        f"{base_dir}/unet/wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/diffusion_models/wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors?download=true",
        f"{base_dir}/unet/wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/diffusion_models/wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors?download=true",
        f"{base_dir}/unet/wan2.2_t2v_high_noise_14B_fp8_scaled.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/diffusion_models/wan2.2_t2v_high_noise_14B_fp8_scaled.safetensors?download=true",
        f"{base_dir}/unet/wan2.2_t2v_low_noise_14B_fp8_scaled.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/diffusion_models/wan2.2_t2v_low_noise_14B_fp8_scaled.safetensors?download=true",
        # f"{base_dir}/unet/wan2.2_animate_14B_bf16.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/diffusion_models/wan2.2_animate_14B_bf16.safetensors?download=true",
        f"{base_dir}/unet/Wan2_2-Animate-14B_fp8_e4m3fn_scaled_KJ.safetensors": "https://huggingface.co/Kijai/WanVideo_comfy_fp8_scaled/resolve/main/Wan22Animate/Wan2_2-Animate-14B_fp8_e4m3fn_scaled_KJ.safetensors",
        f"{base_dir}/loras/lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors": "https://huggingface.co/Kijai/WanVideo_comfy/resolve/main/Lightx2v/lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors",
        f"{base_dir}/loras/WanAnimate_relight_lora_fp16.safetensors": "https://huggingface.co/Kijai/WanVideo_comfy/resolve/main/LoRAs/Wan22_relight/WanAnimate_relight_lora_fp16.safetensors",
        f"{base_dir}/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors",
        f"{base_dir}/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors",
        f"{base_dir}/loras/wan2.2_t2v_lightx2v_4steps_lora_v1_low_noise.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/loras/wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors?download=true",
        f"{base_dir}/loras/wan2.2_t2v_lightx2v_4steps_lora_v1_high_noise.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/loras/wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors?download=true",
        # f"{base_dir}/unet/wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors": "https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/diffusion_models/wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors?download=true",
        # f"{base_dir}/unet/Wan2_1-T2V-14B_fp8_e4m3fn.safetensors": "https://huggingface.co/Kijai/WanVideo_comfy/resolve/main/Wan2_1-T2V-14B_fp8_e4m3fn.safetensors?download=true",
        # f"{base_dir}/unet/wan2.1-i2v-14b-480p-Q8_0.gguf": "https://huggingface.co/city96/Wan2.1-I2V-14B-480P-gguf/resolve/main/wan2.1-i2v-14b-480p-Q8_0.gguf?download=true",
        # f"{base_dir}/unet/wan2.1-i2v-14b-720p-Q8_0.gguf": "https://huggingface.co/city96/Wan2.1-I2V-14B-720P-gguf/resolve/main/wan2.1-i2v-14b-720p-Q8_0.gguf?download=true",
        # f"{base_dir}/unet/wan2.1-t2v-14b-Q8_0.gguf": "https://huggingface.co/city96/Wan2.1-T2V-14B-gguf/resolve/main/wan2.1-t2v-14b-Q8_0.gguf?download=true",
    }

    # Download each model using aria2c directly to its destination
    for destination, url in urls.items():
        subprocess.run(f"aria2c --console-log-level=error -c -x 16 -s 16 -k 1M -d {Path(destination).parent} -o {Path(destination).name} {url}", shell=True, check=True)

wan = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("git")
    .apt_install("nano")
    .apt_install("ffmpeg")
    .apt_install("libgl1-mesa-glx")
    .apt_install("libglib2.0-0")
    .apt_install("aria2")  # Install aria2 for downloading
    .pip_install("comfy-cli")
    .pip_install("hf_transfer")
    .pip_install("onnxruntime-gpu")
    .pip_install("ninja")  # Required for building CUDA extensions
    .pip_install("sageattention==1.0.6")  # Install SageAttention package
    .env({"HF_HUB_ENABLE_HF_TRANSFER": "1"})
    .run_function(download_with_aria2c)
    .run_function(install_wanvideo_wrapper)
    .run_commands(
        #for new customnodes use the same format and just change the github link
        "comfy node install https://github.com/city96/ComfyUI-GGUF",
        # "comfy node install https://github.com/Fannovel16/ComfyUI-Frame-Interpolation.git",
        # "comfy node install https://github.com/cubiq/ComfyUI_essentials.git",
        "comfy node install https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite.git",
        "comfy node install https://github.com/kijai/ComfyUI-KJNodes.git",
        "comfy node install https://github.com/rgthree/rgthree-comfy.git",
        "comfy node install https://github.com/Fannovel16/comfyui_controlnet_aux",
        "comfy node install https://github.com/kijai/ComfyUI-segment-anything-2",
        # "comfy node install https://github.com/kijai/ComfyUI-Florence2.git",
        # "comfy node install https://github.com/SLAPaper/ComfyUI-Image-Selector.git",
        # "comfy node install https://github.com/pythongosssss/ComfyUI-Custom-Scripts.git",
        # "comfy node install https://github.com/Suzie1/ComfyUI_Comfyroll_CustomNodes",
        "comfy node install https://github.com/talesofai/comfyui-browser.git",
        "comfy node install https://github.com/hayden-fr/ComfyUI-Model-Manager.git",
        # "comfy node install https://github.com/kijai/ComfyUI-WanVideoWrapper.git",
        # "comfy node install https://github.com/kijai/ComfyUI-HunyuanVideoWrapper.git",

    )

)

app = modal.App(name="wan-comfyui", image=wan)
@app.function(
    allow_concurrent_inputs=10,
    max_containers=1,
    scaledown_window=30,
    timeout=3200,
    gpu="a10g", # here you can change the gpu, i recommend either a10g or T4
)
@modal.web_server(8000, startup_timeout=60)
def ui():
    subprocess.Popen("comfy launch -- --listen 0.0.0.0 --port 8000", shell=True)

