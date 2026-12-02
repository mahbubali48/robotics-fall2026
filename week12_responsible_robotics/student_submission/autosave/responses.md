# Week 12: Responsible Robotics by Design responses

- Name: Mahbub Ali
- Email: mahbub.ali86@login.cuny.edu

## final.course_reflection

This was honestly one of my favorite labs of the semester. I especially enjoyed the focus on human interaction, accommodations, and accessibility. It was interesting to see how responsible robotics goes beyond making a robot function correctly and also considers how people with different needs can safely and comfortably interact with it. I liked exploring how different feedback methods, controls, and safety features could make a robotic system more accessible and inclusive.

This activity positively affected my motivation to work on similar projects in the future. It reinforced how important it is to consider the people who will actually use or interact with technology, rather than focusing only on technical performance. The lab was also especially relevant to our upcoming ethics audit presentation and our final project, which focuses on developing an autonomous trash collection robot. It helped me think more carefully about how our robot should navigate around pedestrians, respect personal space, accommodate different needs, and maintain human safety and control. These considerations are especially important because our robot is designed to operate in shared public spaces.

Another thing I really appreciated was how interactive and straightforward the lab was. Being able to adjust settings, run tests, and immediately see the results made the experience engaging and easy to follow. I also liked that everything ran directly through Python without requiring Docker, which made the setup much simpler and was less strenuous on my laptop. Overall, I thought this lab was quick, fun, interactive, and meaningful. It covered important concepts without feeling overly complicated while reinforcing the importance of responsible design in real world robotics.

## final.synthesis

Responsible design concerns influenced both the architecture and behavior of the assistive robot by turning ethical principles into measurable engineering requirements. Throughout the three missions, I adjusted how the robot processes information, makes decisions, interacts with people, and responds to uncertain situations. 

For privacy, I configured the robot to collect only event features and process sensor information locally instead of storing raw video. I also enabled just-in-time consent, identifier removal, role based access, and user accessible deletion, with a maximum retention period of 24 hours. These changes reduced unnecessary data collection while maintaining a task utility of 0.84 and a privacy risk score of 1. For fairness, I examined performance across four conditions and found that the original configuration produced unequal detection results. By introducing an alternate sensor and adjusting the detection threshold to 0.50, the worst group true positive rate increased to 1.00, and TPR disparity decreased to 0.00. However, the darker scene condition still had a false positive rate of 0.25, demonstrating that improving detection does not eliminate every error. Safety and accessibility requirements also changed the robot's operating policies. I limited its speed near people to 0.20 m/s, established a minimum personal space distance of 0.80 meters, and required a confidence threshold of 0.75 before autonomous action. Visual and audio feedback, text controls, and physical stopping mechanisms provided multiple ways for people to interact with the system. Human confirmation was required for consequential actions, while uncertain perception or network failure triggered a safe stop and request for assistance.

These decisions introduced trade offs between efficiency, privacy, autonomy, and reliability. Although all three missions passed their simulated requirements, the evidence remains limited. The tests use simplified scenarios and small datasets that cannot fully represent unpredictable real world conditions. Additional testing, accessibility evaluation, and human oversight would be necessary before deploying such a robot in public environments.

## mission_1.lifecycle

When the robot detects a person who may need assistance, its sensors collect information that is processed locally to extract relevant event features. Raw video is not stored, and identifying information is removed from event logs. Assistance interactions use just-in-time opt-in consent. Authorized personnel can access the remaining logs through role based permissions. Records are retained for a maximum of 24 hours, and users can request deletion of their information. This ensures that data is handled responsibly throughout its lifecycle.

## mission_1.necessity

I chose to collect only event features because the robot's main purpose is to identify when someone may need assistance, not to collect unnecessary personal information. Processing sensor data locally allows the robot to recognize relevant situations while reducing privacy risks. I deliberately excluded continuous video recordings, identifiable images, and unnecessary personal identifiers. This approach minimizes data collection while maintaining a task utility of 0.84, which exceeds the required minimum of 0.80.

## mission_1.tradeoff

The results show that the robot can maintain useful assistance detection while reducing privacy risks. The task utility of 0.84 exceeds the required minimum of 0.80, while the privacy risk score of 1 meets the acceptable limit. By avoiding raw video storage and minimizing collected information, the design prioritizes privacy without significantly limiting functionality. However, these simulated checks do not guarantee complete privacy. For example, an authorized employee could misuse their access to event logs, which would require additional auditing and monitoring beyond the current tests.

## mission_2.diagnosis

Before applying the intervention, the robot performed best in well lit conditions, with a true positive rate of 1.00 and a false positive rate of 0.00. Low light and darker scene conditions both had true positive rates of 0.50 and false positive rates of 0.25, while the mobility aid present condition had a true positive rate of 0.50 and a false positive rate of 0.00. False negatives are particularly concerning because the robot could fail to recognize someone who needs assistance. False positives also matter because they could lead to unnecessary interactions. These differences show why evaluating performance across multiple conditions is important.

## mission_2.intervention

I selected the alternate sensor intervention and adjusted the detection threshold to 0.50 to make the robot more reliable across different conditions. The additional sensor helps compensate for limitations in the original perception system by improving detection scores in more challenging environments. Simply lowering the threshold could cause the robot to incorrectly identify people as needing assistance without fixing the underlying sensor limitations. By improving the sensing system itself, the robot can make better decisions without relying only on a more permissive threshold. However, this approach assumes the alternate sensor works consistently across different environments, which would require further testing outside the simulation.

## mission_2.tradeoffs

The intervention improved fairness by reducing the TPR disparity from 0.50 to 0.00 while achieving a worst group true positive rate of 1.00. People in low light conditions, darker scenes, and situations involving mobility aids benefit from more consistent assistance detection. However, the darker scene condition still has a false positive rate of 0.25, which could cause unnecessary interactions. Minimum automated coverage remains at 0.75, and the human review rate is 0.00, so there is no additional reviewer workload in this configuration. These results are based on only 32 simulated samples, so real world performance and reliability remain uncertain.

## mission_3.accessibility

The robot uses visual feedback, audio feedback, text controls, and a physical stop button to support people with different accessibility needs. Visual indicators and text controls allow users who cannot rely on sound to understand and interact with the system. Audio feedback and the physical stop button provide alternatives for users who cannot rely on visual information. These methods complement each other because they provide different ways to receive information and control the robot. However, the design may still be difficult for users with limited mobility or dexterity who cannot easily reach the physical stop button. Additional accessibility features would be needed.

## mission_3.authority

The robot may act autonomously when its perception confidence is at least 0.75 and its actions remain within the configured safety limits, including the maximum speed and personal space distance. Actions with significant consequences require human confirmation before proceeding. Users and authorized operators should be able to stop the robot through the independent emergency stop and physical stop control. When perception becomes uncertain or the network fails, the robot must stop and request assistance instead of continuing automatically. This allocation of authority allows the robot to handle routine tasks efficiently while keeping people responsible for important decisions and emergency interventions.

## mission_3.scenario_trace

When the robot detects a nearby person, its sensors provide information that triggers the safety policy, limiting movement to 0.20 m/s and maintaining at least 0.80 meters of personal space. The robot communicates its status through visual and audio feedback while continuing only within these limits. If perception confidence falls below 0.75, the robot stops and requests human assistance instead of making an uncertain decision. If the network or model fails, the local fallback policy also stops the robot and requests help. These safeguards prevent the robot from continuing potentially unsafe actions without reliable information or appropriate human oversight.
