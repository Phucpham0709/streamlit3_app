import streamlit as st

col1, col2, col3, col4, col5 = st.columns(5)
col6, col7 = st.columns([2,1])
with col1:
	b1 = st.button('Con mèo')
with col2:
	b2 = st.button('Con chó')
with col3:
	b3 = st.button('Con khỉ')
with col4:
	b4 = st.button('Đại bàng')
with col5:
	b5 = st.button('Con gà')

if b1:
	with col6:
		st.write('Âm thanh')
		audio = open('./sound/cat.wav', 'rb')
		st.audio(audio, format='audio/wav')

		st.write('Video')
		video = 'https://www.youtube.com/watch?v=c5yxUMqIAfo'
		st.video(video, format='video/mp4')
	with col7:	
		image = './picture/picture1.jpg'
		st.image(image, caption='Con mèo')	

if b2:
	with col6:
		st.write('Âm thanh')
		audio = open('./sound/dog.wav', 'rb')
		st.audio(audio, format='audio/wav')

		st.write('Video')
		video = 'https://www.youtube.com/watch?v=Ad6ZlvtIrNY'
		st.video(video, format='video/mp4')
	with col7:	
		image = './picture/picture2.jpg'
		st.image(image, caption='Con chó')	

if b3:
	with col6:
		st.write('Âm thanh')
		audio = open('./sound/monkey.wav', 'rb')
		st.audio(audio, format='audio/wav')

		st.write('Video')
		video = 'https://www.youtube.com/watch?v=_bmcwEK4a1A'
		st.video(video, format='video/mp4')
	with col7:	
		image = './picture/picture3.jpg'
		st.image(image, caption='Con khỉ')	

if b4:
	with col6:
		st.write('Âm thanh')
		audio = open('./sound/eagle.wav', 'rb')
		st.audio(audio, format='audio/wav')

		st.write('Video')
		video = 'https://www.youtube.com/watch?v=WSGFatM1ktU'
		st.video(video, format='video/mp4')
	with col7:	
		image = './picture/picture4.jpg'
		st.image(image, caption='Đại bàng')	

if b5:
	with col6:
		st.write('Âm thanh')
		audio = open('sound/chicken.wav', 'rb')
		st.audio(audio, format='audio/wav')

		st.write('Video')
		video = 'https://www.youtube.com/watch?v=dZB7vWsb1Co'
		st.video(video, format='video/mp4')
	with col7:	
		image = 'picture/picture5.jpg'
		st.image(image, caption='Con gà')	
