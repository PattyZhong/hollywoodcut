import streamlit as st
import os
import io
from PIL import Image
from google import genai
from google.genai import types

# 页面配置
st.set_page_config(page_title="AI 瞬间探班", layout="centered")

st.title("🎬 AI 瞬间探班 (Instant MovieSet)")
st.markdown("只需一次点击，生成一张你与电影主角在片场休息的真实合照！")

# 1. UI 界面：极简上传与输入
with st.sidebar:
    st.header("⚙️ 设置")
    api_key = st.text_input("🔑 Gemini API Key", type="password", help="请前往 Google AI Studio 获取")
    st.markdown("[获取 Gemini API 密钥](https://ai.google.dev/gemini-api/docs/api-key?hl=zh-cn)")

uploaded_file = st.file_uploader("上传一张你的正面照", type=["jpg", "jpeg", "png"])
movie_name = st.text_input("想去哪部电影探班？", placeholder="例如：星际穿越、黑客帝国...")

if st.button("一键生成", type="primary", use_container_width=True):
    if not api_key:
        st.warning("请先在左侧边栏配置您的 Gemini API Key！")
    elif not uploaded_file:
        st.warning("请先上传照片！")
    elif not movie_name:
        st.warning("请输入电影名称！")
    else:
        try:
            # 初始化 Google GenAI 客户端
            client = genai.Client(api_key=api_key)
            
            with st.spinner("导演正在布景..."):
                # 2. 导演黑盒 (LLM 自动化) - 增加精准相貌提取任务
                prompt_template = f"""你现在是全自动视觉工程师。当收到电影名 {movie_name} 和用户照片时，请直接输出一段 150 字以内的英文生图指令。
指令必须包含：
人物代称： 严禁真实姓名。用 'The legendary actor in {movie_name} character costume' 代替。
用户外观： 请细致观察附带的照片，将该用户的面部特征（如性别、年龄段、发型、是否戴眼镜、脸型、种族特征等）极其详细地转换为英文描述，例如 'A 30-year-old Asian man with short spiky hair and black round glasses, wearing a {movie_name} era appropriate crew jacket/costume'.
片场环境： 背景必须有三脚架、胶带、半开的遮阳伞、或者写有剧组代号的纸箱。
画质模拟： 必须包含 'shot on a 2026 flagship smartphone', 'grainy texture', 'natural ambient lighting', 'slightly off-center composition' 以增强真实感。"""

                # 读取图片加载为 PIL Image，供多模态大模型读取
                user_image = Image.open(uploaded_file)
                
                # 调用 Gemini Flash 自动编写复杂 Image Prompt，并传入图像
                st.toast("正在构思分镜并解析人脸特征...")
                llm_response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=[user_image, prompt_template]
                )
                image_prompt = llm_response.text.strip()
                
                with st.expander("AI 生成的导演指令 (Debug)", expanded=False):
                    st.write(image_prompt)

                # 3. 视觉对齐生成 (Image Gen - Nano Banana 2 逻辑)
                st.toast("正在呼叫摄影指导配置机位...")
                
                # 转换参考图并构造配置
                # 备注：此处演示了如何向生图大模型传入 Prompt 和参考属性。
                # 由于原生 GenAI Python SDK 尚在更新对强 Identity Preservation 的直接参数映射，
                # 这里提供兼容最新 API 思路的伪参数/拓展配置位 (可对接你实际的 Nano Banana 2 内部接口)。
                image_bytes = uploaded_file.getvalue()
                
                result = client.models.generate_images(
                    model='imagen-4.0-generate-001', # 更新至最新 Imagen 4
                    prompt=image_prompt,
                    config=types.GenerateImagesConfig(
                        number_of_images=1,
                        output_mime_type="image/jpeg",
                        aspect_ratio="1:1",
                        person_generation="ALLOW_ADULT",
                        # 以下为伪代码/非官方拓展位，示范应对 "Nano Banana 2" 的特调约束：
                        # reference_images=[types.Part.from_bytes(image_bytes, uploaded_file.type)],
                        # face_strength=0.85,
                        # style_strength=0.6,
                    )
                )

                # 4. 结果展示
                generated_image = result.generated_images[0]
                final_img = Image.open(io.BytesIO(generated_image.image.image_bytes))

                st.success("拍摄完成！")
                st.image(final_img, caption="BTS 侧拍合影", use_container_width=True)

                # 提供下载
                buf = io.BytesIO()
                final_img.save(buf, format="JPEG")
                st.download_button(
                    label="📷 下载高清片场照",
                    data=buf.getvalue(),
                    file_name=f"bts_{movie_name}.jpg",
                    mime="image/jpeg",
                    use_container_width=True
                )
                
        except Exception as e:
            st.error(f"生成失败，片场发生了点意外: {str(e)}")
