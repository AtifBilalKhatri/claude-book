#!/usr/bin/env python3
"""
Speech-to-Text component using Whisper for the VLA pipeline
"""

import rospy
import whisper
import pyaudio
import numpy as np
from std_msgs.msg import String
import tempfile
import wave
import os


class WhisperTranscriber:
    def __init__(self, model_size="base"):
        """
        Initialize Whisper transcriber

        Args:
            model_size (str): Size of the Whisper model ('tiny', 'base', 'small', 'medium', 'large')
        """
        rospy.loginfo(f"Loading Whisper model: {model_size}")
        self.model = whisper.load_model(model_size)
        self.audio_format = pyaudio.paInt16
        self.channels = 1
        self.rate = 16000
        self.chunk = 1024
        self.audio = pyaudio.PyAudio()

        # Initialize ROS publisher for transcribed text
        self.text_pub = rospy.Publisher('/vla/speech_text', String, queue_size=10)

    def record_audio(self, duration=5):
        """
        Record audio for specified duration

        Args:
            duration (int): Recording duration in seconds

        Returns:
            numpy.ndarray: Audio data
        """
        rospy.loginfo(f"Recording audio for {duration} seconds...")

        stream = self.audio.open(
            format=self.audio_format,
            channels=self.channels,
            rate=self.rate,
            input=True,
            frames_per_buffer=self.chunk
        )

        frames = []
        for _ in range(0, int(self.rate / self.chunk * duration)):
            data = stream.read(self.chunk)
            frames.append(data)

        stream.stop_stream()
        stream.close()

        # Convert to numpy array
        audio_data = b''.join(frames)
        audio_np = np.frombuffer(audio_data, dtype=np.int16)

        return audio_np.astype(np.float32) / 32768.0  # Normalize to [-1, 1]

    def transcribe_audio(self, audio_data):
        """
        Transcribe audio data using Whisper

        Args:
            audio_data (numpy.ndarray): Normalized audio data

        Returns:
            str: Transcribed text
        """
        rospy.loginfo("Transcribing audio with Whisper...")

        # Transcribe the audio
        result = self.model.transcribe(audio_data)
        text = result["text"].strip()

        rospy.loginfo(f"Transcription result: {text}")
        return text

    def transcribe_from_microphone(self, duration=5):
        """
        Record from microphone and transcribe

        Args:
            duration (int): Recording duration in seconds

        Returns:
            str: Transcribed text
        """
        audio_data = self.record_audio(duration)
        transcription = self.transcribe_audio(audio_data)

        # Publish the transcription
        text_msg = String()
        text_msg.data = transcription
        self.text_pub.publish(text_msg)

        return transcription


def main():
    rospy.init_node('whisper_transcriber', anonymous=True)

    transcriber = WhisperTranscriber(model_size="base")

    try:
        while not rospy.is_shutdown():
            rospy.loginfo("Listening for voice command (speak now)...")
            transcription = transcriber.transcribe_from_microphone(duration=5)

            if transcription:
                rospy.loginfo(f"Command received: {transcription}")
            else:
                rospy.loginfo("No speech detected, trying again...")

            # Wait before next recording
            rospy.sleep(2)

    except KeyboardInterrupt:
        rospy.loginfo("Shutting down whisper transcriber...")
    finally:
        transcriber.audio.terminate()


if __name__ == '__main__':
    main()