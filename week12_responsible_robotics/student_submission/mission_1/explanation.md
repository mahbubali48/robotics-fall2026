# mission_1 explanations

## necessity

I chose to collect only event features because the robot's main purpose is to identify when someone may need assistance, not to collect unnecessary personal information. Processing sensor data locally allows the robot to recognize relevant situations while reducing privacy risks. I deliberately excluded continuous video recordings, identifiable images, and unnecessary personal identifiers. This approach minimizes data collection while maintaining a task utility of 0.84, which exceeds the required minimum of 0.80.

## lifecycle

When the robot detects a person who may need assistance, its sensors collect information that is processed locally to extract relevant event features. Raw video is not stored, and identifying information is removed from event logs. Assistance interactions use just-in-time opt-in consent. Authorized personnel can access the remaining logs through role based permissions. Records are retained for a maximum of 24 hours, and users can request deletion of their information. This ensures that data is handled responsibly throughout its lifecycle.

## tradeoff

The results show that the robot can maintain useful assistance detection while reducing privacy risks. The task utility of 0.84 exceeds the required minimum of 0.80, while the privacy risk score of 1 meets the acceptable limit. By avoiding raw video storage and minimizing collected information, the design prioritizes privacy without significantly limiting functionality. However, these simulated checks do not guarantee complete privacy. For example, an authorized employee could misuse their access to event logs, which would require additional auditing and monitoring beyond the current tests.
