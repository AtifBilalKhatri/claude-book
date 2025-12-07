#!/usr/bin/env python3
"""
Action planning component using LLM for the VLA pipeline
"""

import rospy
from std_msgs.msg import String
from geometry_msgs.msg import Pose
import openai
import json
import re


class ActionPlanner:
    def __init__(self, openai_api_key=None):
        """
        Initialize action planner with LLM

        Args:
            openai_api_key (str): OpenAI API key (if using OpenAI)
        """
        if openai_api_key:
            openai.api_key = openai_api_key

        # Subscribe to speech text
        self.text_sub = rospy.Subscriber('/vla/speech_text', String, self.text_callback)

        # Publisher for planned actions
        self.action_pub = rospy.Publisher('/vla/planned_actions', String, queue_size=10)

        # Store robot capabilities
        self.robot_capabilities = {
            "locomotion": ["walk_forward", "walk_backward", "turn_left", "turn_right", "stop"],
            "manipulation": ["grasp", "release", "lift", "lower", "move_arm"],
            "navigation": ["move_to_location", "avoid_obstacle", "follow_path"],
            "sensors": ["look_at", "detect_object", "measure_distance"]
        }

    def text_callback(self, msg):
        """
        Callback for received speech text

        Args:
            msg (String): Speech transcription message
        """
        rospy.loginfo(f"Planning actions for: {msg.data}")
        actions = self.plan_actions(msg.data)

        if actions:
            action_msg = String()
            action_msg.data = json.dumps(actions)
            self.action_pub.publish(action_msg)
            rospy.loginfo(f"Planned actions: {actions}")

    def plan_actions(self, command):
        """
        Plan sequence of actions based on voice command

        Args:
            command (str): Voice command to plan actions for

        Returns:
            list: List of planned actions
        """
        rospy.loginfo(f"Planning actions for command: {command}")

        # Create a prompt for the LLM
        prompt = f"""
        You are a robotics action planner. Given the following voice command,
        break it down into a sequence of executable robot actions.

        Robot capabilities: {self.robot_capabilities}

        Voice command: "{command}"

        Respond with a JSON list of actions. Each action should be a dictionary with:
        - "action": the action name
        - "parameters": any required parameters

        Example response for "pick up the red ball and bring it to me":
        [
            {{"action": "detect_object", "parameters": {{"object": "red ball"}}}},
            {{"action": "move_to_location", "parameters": {{"x": 1.0, "y": 0.5}}}},
            {{"action": "grasp", "parameters": {{"object": "red ball"}}}},
            {{"action": "turn_towards", "parameters": {{"direction": "home"}}}},
            {{"action": "move_to_location", "parameters": {{"x": 0.0, "y": 0.0}}}},
            {{"action": "release", "parameters": {{"object": "red ball"}}}}
        ]

        Actions:
        """

        try:
            # Using OpenAI API (you could also use other LLMs)
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1
            )

            # Extract the JSON from the response
            response_text = response.choices[0].message.content.strip()

            # Extract JSON from the response (in case it includes extra text)
            json_match = re.search(r'\[.*\]', response_text, re.DOTALL)
            if json_match:
                actions_json = json_match.group(0)
                actions = json.loads(actions_json)
                return actions
            else:
                rospy.logerr("Could not extract JSON from LLM response")
                return []

        except Exception as e:
            rospy.logerr(f"Error planning actions: {e}")
            # Fallback: simple command parsing
            return self.fallback_plan(command)

    def fallback_plan(self, command):
        """
        Fallback action planning using simple parsing

        Args:
            command (str): Voice command

        Returns:
            list: List of planned actions
        """
        command_lower = command.lower()
        actions = []

        if "pick" in command_lower or "grasp" in command_lower or "grab" in command_lower:
            actions.append({"action": "detect_object", "parameters": {"object": "target"}})
            actions.append({"action": "move_to_location", "parameters": {"x": 1.0, "y": 0.0}})
            actions.append({"action": "grasp", "parameters": {"object": "target"}})

        if "move" in command_lower or "go" in command_lower or "walk" in command_lower:
            if "forward" in command_lower:
                actions.append({"action": "walk_forward", "parameters": {"distance": 1.0}})
            elif "backward" in command_lower:
                actions.append({"action": "walk_backward", "parameters": {"distance": 1.0}})
            elif "left" in command_lower:
                actions.append({"action": "turn_left", "parameters": {"angle": 90}})
            elif "right" in command_lower:
                actions.append({"action": "turn_right", "parameters": {"angle": 90}})

        if "place" in command_lower or "put" in command_lower or "release" in command_lower:
            actions.append({"action": "release", "parameters": {"object": "held_object"}})

        if not actions:
            # Simple movement commands
            if "stop" in command_lower:
                actions.append({"action": "stop", "parameters": {}})

        return actions


def main():
    rospy.init_node('action_planner', anonymous=True)

    # Get OpenAI API key from ROS parameter server or environment
    api_key = rospy.get_param('~openai_api_key', None)
    if not api_key:
        api_key = os.environ.get('OPENAI_API_KEY', None)

    if not api_key:
        rospy.logwarn("No OpenAI API key provided, using fallback planner only")

    planner = ActionPlanner(openai_api_key=api_key)

    try:
        rospy.loginfo("Action planner is running...")
        rospy.spin()
    except KeyboardInterrupt:
        rospy.loginfo("Shutting down action planner...")


if __name__ == '__main__':
    main()