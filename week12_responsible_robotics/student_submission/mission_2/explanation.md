# mission_2 explanations

## diagnosis

Before applying the intervention, the robot performed best in well lit conditions, with a true positive rate of 1.00 and a false positive rate of 0.00. Low light and darker scene conditions both had true positive rates of 0.50 and false positive rates of 0.25, while the mobility aid present condition had a true positive rate of 0.50 and a false positive rate of 0.00. False negatives are particularly concerning because the robot could fail to recognize someone who needs assistance. False positives also matter because they could lead to unnecessary interactions. These differences show why evaluating performance across multiple conditions is important.

## intervention

I selected the alternate sensor intervention and adjusted the detection threshold to 0.50 to make the robot more reliable across different conditions. The additional sensor helps compensate for limitations in the original perception system by improving detection scores in more challenging environments. Simply lowering the threshold could cause the robot to incorrectly identify people as needing assistance without fixing the underlying sensor limitations. By improving the sensing system itself, the robot can make better decisions without relying only on a more permissive threshold. However, this approach assumes the alternate sensor works consistently across different environments, which would require further testing outside the simulation.

## tradeoffs

The intervention improved fairness by reducing the TPR disparity from 0.50 to 0.00 while achieving a worst group true positive rate of 1.00. People in low light conditions, darker scenes, and situations involving mobility aids benefit from more consistent assistance detection. However, the darker scene condition still has a false positive rate of 0.25, which could cause unnecessary interactions. Minimum automated coverage remains at 0.75, and the human review rate is 0.00, so there is no additional reviewer workload in this configuration. These results are based on only 32 simulated samples, so real world performance and reliability remain uncertain.
