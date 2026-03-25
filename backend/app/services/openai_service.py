from openai import OpenAI

from app.config import settings


client = OpenAI(api_key=settings.openai_api_key)


def transcribe_audio(audio_bytes: bytes, filename: str = "audio.ogg") -> str:
    response = client.audio.transcriptions.create(
        model=settings.openai_transcribe_model,
        file=(filename, audio_bytes),
    )
    return response.text.strip()


def generate_json(prompt: str) -> str:
    response = client.chat.completions.create(
        model=settings.openai_model,
        messages=[
            {"role": "system", "content": "Return only valid JSON."},
            {"role": "user", "content": prompt},
        ],
        response_format={"type": "json_object"},
        temperature=0.6,
    )
    return response.choices[0].message.content or "{}"


def generate_text(system_prompt: str, user_input: str) -> str:
    response = client.chat.completions.create(
        model=settings.openai_model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input},
        ],
        temperature=0.6,
    )
    return response.choices[0].message.content or ""
