from io import BytesIO

import moviepy
from gtts import gTTS
from moviepy.audio.AudioClip import CompositeAudioClip
from moviepy.audio.fx.audio_loop import audio_loop
from moviepy.audio.io.AudioFileClip import AudioFileClip
from moviepy.video.VideoClip import TextClip
from moviepy.video.compositing.concatenate import concatenate
from moviepy.video.io.VideoFileClip import VideoFileClip
from moviepy.video.compositing.CompositeVideoClip import CompositeVideoClip
import moviepy.video.fx.all as vfx
from pydub import AudioSegment

from horoscope import Horoscope

all_horoscope = {}

signs_list = ['aries', 'taurus', 'gemini', 'cancer', 'leo', 'virgo', 'libra', 'scorpio', 'sagittarius', 'capricorn',
              'aquarius', 'pisces']

aries_daily = Horoscope('aries').daily_horoscope()
taurus_daily = Horoscope('taurus').daily_horoscope()
gemini_daily = Horoscope('gemini').daily_horoscope()
cancer_daily = Horoscope('cancer').daily_horoscope()
leo_daily = Horoscope('leo').daily_horoscope()
virgo_daily = Horoscope('virgo').daily_horoscope()
libra_daily = Horoscope('libra').daily_horoscope()
scorpio_daily = Horoscope('scorpio').daily_horoscope()
sagittarius_daily = Horoscope('sagittarius').daily_horoscope()
capricorn_daily = Horoscope('capricorn').daily_horoscope()
aquarius_daily = Horoscope('aquarius').daily_horoscope()
pisces_daily = Horoscope('pisces').daily_horoscope()

# basename = './videos/'
# inputfile = basename + "pisces.mp4"

daily_text_dict = {'aries': aries_daily, 'taurus': taurus_daily, 'gemini': gemini_daily,
                   'cancer': cancer_daily, 'libra': libra_daily,
                   'leo': leo_daily, 'virgo': virgo_daily, 'scorpio': scorpio_daily,
                   'sagittarius': sagittarius_daily, 'aquarius': aquarius_daily,
                   'capricorn': capricorn_daily, 'pisces': pisces_daily}

video_file_name = {'aries': 'aries.mp4', 'taurus': 'taurus.mp4', 'gemini': 'gemini.mp4',
                   'cancer': 'cancer.mp4', 'libra': 'libra.mp4', 'aquarius': 'aquarius.mp4',
                   'leo': 'leo.mp4', 'virgo': 'virgo.mp4', 'scorpio': 'scorpio.mp4',
                   'sagittarius': 'sagittarius.mp4',
                   'capricorn': 'capricorn.mp4', 'pisces': 'pisces.mp4'}


# # outputfile = basename + ".new.mp4"
# print(video_file_dict.get(aries_daily))
def get_file(daily_text):
    basename = './videos/'
    inputfile = basename + video_file_name.get(daily_text)
    print(inputfile)
    return inputfile


# inputfile = get_file('aries')

video_file_size_est = VideoFileClip('./videos/aries.mp4')
# duration = video_file.duration  # duration
w, h = moviesize = video_file_size_est.size


#
# text_in = pisces_daily
# # split the text first
# text_in = text_in.replace('.', '. ')
# text_in = text_in.replace('!', '. ')
# text_in = text_in.replace('?', '. ')
# text_list = text_in.split(" ")


def add_text_clip(text_to_add):
    text_in = text_to_add
    text_in = text_in.replace('.', '. ')
    text_in = text_in.replace('!', '. ')
    text_in = text_in.replace('?', '. ')
    text_list = text_in.split(" ")

    clip_list = []
    i = 0
    b = 0
    while len(text_list) + 1 > b:

        text = str(" ".join(text_list[i:b]))
        try:
            txt_clip = TextClip(text, fontsize=70, color='white', size=moviesize, bg_color='transparent',
                                method='caption',
                                font='Arial', stroke_color='orange',
                                align='West').set_duration(0.42)
            clip_list.append(txt_clip)
            b += 1

        except UnicodeEncodeError:
            txt_clip = TextClip("Issue with text", fontsize=70, color='white').set_duration(2)
            clip_list.append(txt_clip)

    # final_text_clip = concatenate(clip_list, method="compose")
    return clip_list
    #


# final_text_clip = concatenate(clip_list, method="compose")

# clip_list = []
# i = 0
# b = 0
# while len(text_list) + 1 > b:
#
#     text = str(" ".join(text_list[i:b]))
#     try:
#         txt_clip = TextClip(text, fontsize=70, color='white', size=moviesize, bg_color='transparent', method='caption',
#                             font='Arial', stroke_color='orange',
#                             align='West').set_duration(0.42)
#         clip_list.append(txt_clip)
#         b += 1
#
#     except UnicodeEncodeError:
#         txt_clip = TextClip("Issue with text", fontsize=70, color='white').set_duration(2)
#         clip_list.append(txt_clip)
# #
# final_text_clip = concatenate(clip_list, method="compose")

def get_sound(text_clip):  # pass horoscope string to get sound (tts)
    # text_clip = add_text_clip(text)
    text_in = text_clip
    text_in = text_clip.replace('.', '. ')
    text_in = text_clip.replace('!', '. ')
    text_in = text_clip.replace('?', '. ')
    text_list = text_clip.split(" ")

    mp3_fp = BytesIO()
    speech = gTTS(text=text_clip, lang='en', slow=False, tld='com.au')
    speech.write_to_fp(mp3_fp)
    mp3_fp.seek(0)
    sound = AudioSegment.from_mp3(mp3_fp)

    return sound


# for x in signs_list:
#     text_to_add = add_text_clip(daily_text_dict.get(x))
#     final_text_clip = concatenate(text_to_add, method="compose")
#     sound = get_sound(daily_text_dict.get(x))
#     # text_to_add = add_text_clip(pisces_daily)
#     #
#     # final_text_clip = concatenate(text_to_add, method="compose")
#     # sound = get_sound(pisces_daily)
#
#     duration_of_text = final_text_clip.duration + 1


def speed_swifter(sound, speed=1.0):
    sound_with_altered_frame_rate = sound._spawn(
        sound.raw_data, overrides={"frame_rate": int(sound.frame_rate * speed)})
    return sound_with_altered_frame_rate


# song = AudioSegment.from_mp3(mp3_fp)

# for x in signs_list:
#     # print(daily_text_dict.get(''))
#     text_to_add = add_text_clip(daily_text_dict.get(x))
#     final_text_clip = concatenate(text_to_add, method="compose")
#     sound = get_sound(daily_text_dict.get(x))
#     slower_sound = speed_swifter(sound, 1.12)
#     audio_file = slower_sound.export(x + '.mp3', format="mp3")
#     audio = AudioFileClip(x + '.mp3')
#     duration_of_text = final_text_clip.duration + 1
#     video_file_name_out = get_file(x)
#     print(video_file_name_out)
#     video_file = VideoFileClip(video_file_name_out)
#     looped_video = moviepy.video.fx.all.loop(video_file, duration=duration_of_text)
#     # audio = audio_loop(audio, duration=duration_of_text)
#     final = CompositeVideoClip([looped_video, final_text_clip])
#     print(final.duration)
#     # clip1 = vfx.loop(clip1,duration=duration_in_sec) #you can use n=X too
#     clip3 = final.set_audio(audio)
#     clip3.write_videofile(x + "out.mp4")


def generate_video(x):
    # print(daily_text_dict.get(''))
    text_to_add = add_text_clip(daily_text_dict.get(x))
    final_text_clip = concatenate(text_to_add, method="compose")
    sound = get_sound(daily_text_dict.get(x))
    slower_sound = speed_swifter(sound, 1.12)
    audio_file = slower_sound.export(x + '.mp3', format="mp3")
    audio = AudioFileClip(x + '.mp3')
    duration_of_text = final_text_clip.duration + 1
    video_file_name_out = get_file(x)
    print(video_file_name_out)
    video_file = VideoFileClip(video_file_name_out)
    looped_video = moviepy.video.fx.all.loop(video_file, duration=duration_of_text)
    # audio = audio_loop(audio, duration=duration_of_text)
    final = CompositeVideoClip([looped_video, final_text_clip])
    print(final.duration)
    # clip1 = vfx.loop(clip1,duration=duration_in_sec) #you can use n=X too
    clip3 = final.set_audio(audio)
    clip3.write_videofile(x + "out.mp4")


from joblib import Parallel, delayed

element_run = Parallel(n_jobs=-1)(delayed(generate_video)(k) for k in signs_list)

# slower_sound = speed_swifter(sound, 1.12)
# audio_file = slower_sound.export('i.mp3', format="mp3")
#
# # mp3_fp.seek(0)
# # audio_for_video = AudioSegment.from_file(mp3_fp, format="mp3")
# audio = AudioFileClip('i.mp3')
# # duration_of_text = audio.duration
# looped_video = moviepy.video.fx.all.loop(video_file, duration=duration_of_text)
# # audio = audio_loop(audio, duration=duration_of_text)
# final = CompositeVideoClip([looped_video, final_text_clip])
# print(final.duration)
# # clip1 = vfx.loop(clip1,duration=duration_in_sec) #you can use n=X too
# clip3 = final.set_audio(audio)
# clip3.write_videofile("movie_out2.mp4")
