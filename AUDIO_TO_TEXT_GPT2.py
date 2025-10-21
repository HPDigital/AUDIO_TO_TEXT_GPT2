"""
AUDIO_TO_TEXT_GPT2
"""

#!/usr/bin/env python
# coding: utf-8

# In[2]:


from moviepy.editor import VideoFileClip
from pydub import AudioSegment
from openai import OpenAI
from docx import Document
get_ipython().run_line_magic('config', 'IPCompleter.greedy=True')

def convert_mp4_to_text(input_video_path, output_audio_path,output_text_path, api_key):
    client = OpenAI(api_key=api_key)
    video = VideoFileClip(input_video_path)
    audio_file=video.audio.write_audiofile(output_audio_path)
    audio_file= open(output_audio_path, "rb")
    transcription = client.audio.transcriptions.create(model="whisper-1",file=audio_file)
    texto = transcription.text

    doc = Document()
    doc.add_paragraph(texto)
    doc.save (output_text_path)
    print(texto)
    #print("El texto ha sido guardado en archivo_word.docx")




input_video_path = r"C:\Users\HP\Downloads\Tony Ulwick – Put Jobs-To-Be-Done Theory Into Practice With Outcome-Driven Innovation.mp4"
output_audio_path = r"C:\\Users\\HP\\Videos\\Movavi Screen Recorder\\BUSINESS MODEL CANVAS\\texto_videos\\audio.mp3"
output_text_path = r"C:\Users\HP\Downloads\Tony Ulwick – Put Jobs-To-Be-Done Theory Into Practice With Outcome-Driven Innovation.txt"
api_key="YOUR_API_KEY_HERE"

convert_mp4_to_text(input_video_path, output_audio_path,output_text_path, api_key)


# In[ ]:





# In[ ]:






if __name__ == "__main__":
    pass
