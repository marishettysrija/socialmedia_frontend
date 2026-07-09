import gradio as gr
import requests
import os

BACKEND_URL = "https://socialmedia-backend-3-uu44.onrender.com/generate"


def generate_caption(platform, topic, tone):

    payload = {
        "platform": platform,
        "topic": topic,
        "tone": tone
    }

    try:

        response = requests.post(
            BACKEND_URL,
            json=payload,
            timeout=60
        )

        response.raise_for_status()

        return response.json()["caption"]

    except Exception as e:

        return f"Error: {e}"


with gr.Blocks() as demo:

    gr.Markdown("# 📱 Social Media Caption Generator")

    platform = gr.Dropdown(
        ["Instagram", "Facebook", "LinkedIn", "Twitter"],
        label="Platform"
    )

    topic = gr.Textbox(label="Topic")

    tone = gr.Dropdown(
        ["Professional", "Funny", "Inspirational", "Casual"],
        label="Tone"
    )

    btn = gr.Button("Generate Caption")

    output = gr.Textbox(
        label="Generated Caption",
        lines=8
    )

    btn.click(
        generate_caption,
        [platform, topic, tone],
        output
    )


if __name__ == "__main__":

    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )