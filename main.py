import asyncio

from dotenv import load_dotenv
load_dotenv()

import speech_recognition as sr
from openai import OpenAI
from openai.helpers import LocalAudioPlayer

from openai import AsyncOpenAI

client = OpenAI()
async_client = AsyncOpenAI()

async def tts(speech: str):
  async with async_client.audio.speech.with_streaming_response.create(
    model="gpt-4o-mini-tts",
    voice="coral",
    instructions='Always speak in a cheerful manner and with full of delight and happiness',
    input=speech,
    response_format="pcm"
  ) as response:
     await LocalAudioPlayer().play(response)


def main():
  # this is the speech to text recognizer
  r = sr.Recognizer()

  # accessing the user's mic
  with sr.Microphone() as source:
    r.adjust_for_ambient_noise(source) #this will reduce the noise from the microphone
    r.pause_threshold = 2 #pause for 2 seconds after the user stops speaking

    SYSTEM_PROMPT = """
      You're an expert voice agent. You are given the transcript of what the user has said using voice.
      You need to output as if you are a voice agent and whatever you speak will be converted back to audio using AI and played back to the user.
    """

    messages = [
          {
            "role": "system",
            "content": SYSTEM_PROMPT
          },
    ]

    while True:

      print("Speak something...")
      audio = r.listen(source)

      print("Processing audio...(STT)")
      stt = r.recognize_google(audio)

      print("You said: ", stt)

      messages.append(
          {
            'role': 'user',
            'content': stt
          }
      )

      response = client.chat.completions.create(
        model='gpt-4.1-mini',
        messages=messages
      )

      print(f"AI response: {response.choices[0].message.content}")
      asyncio.run(tts(response.choices[0].message.content))
main()