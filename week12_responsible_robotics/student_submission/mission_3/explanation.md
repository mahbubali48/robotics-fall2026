# mission_3 explanations

## scenario_trace

When the robot detects a nearby person, its sensors provide information that triggers the safety policy, limiting movement to 0.20 m/s and maintaining at least 0.80 meters of personal space. The robot communicates its status through visual and audio feedback while continuing only within these limits. If perception confidence falls below 0.75, the robot stops and requests human assistance instead of making an uncertain decision. If the network or model fails, the local fallback policy also stops the robot and requests help. These safeguards prevent the robot from continuing potentially unsafe actions without reliable information or appropriate human oversight.

## accessibility

The robot uses visual feedback, audio feedback, text controls, and a physical stop button to support people with different accessibility needs. Visual indicators and text controls allow users who cannot rely on sound to understand and interact with the system. Audio feedback and the physical stop button provide alternatives for users who cannot rely on visual information. These methods complement each other because they provide different ways to receive information and control the robot. However, the design may still be difficult for users with limited mobility or dexterity who cannot easily reach the physical stop button. Additional accessibility features would be needed.

## authority

The robot may act autonomously when its perception confidence is at least 0.75 and its actions remain within the configured safety limits, including the maximum speed and personal space distance. Actions with significant consequences require human confirmation before proceeding. Users and authorized operators should be able to stop the robot through the independent emergency stop and physical stop control. When perception becomes uncertain or the network fails, the robot must stop and request assistance instead of continuing automatically. This allocation of authority allows the robot to handle routine tasks efficiently while keeping people responsible for important decisions and emergency interventions.
