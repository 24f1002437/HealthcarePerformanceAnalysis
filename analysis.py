# Generated with assistance from Jules (ChatGPT Codex)
# Email for verification: 24f1002437@ds.study.iitm.ac.in

import numpy as np
import matplotlib.pyplot as plt

def analyze_patient_satisfaction():
    """
    Analyzes patient satisfaction scores, calculates the average, compares it
    to the industry target, and generates a trend visualization.
    """
    # Quarterly patient satisfaction scores
    quarters = ['Q1', 'Q2', 'Q3', 'Q4']
    scores = [-0.07, 0.14, 6.7, 7.42]

    # Calculate the average satisfaction score
    average_score = np.mean(scores)

    # Industry target
    industry_target = 4.5

    # Print the analysis results
    print(f"Quarterly Patient Satisfaction Scores: {scores}")
    print(f"Average Patient Satisfaction Score: {average_score:.2f}")
    print(f"Industry Target: {industry_target}")

    if average_score < industry_target:
        print("The average score is below the industry target.")
    else:
        print("The average score is above the industry target.")

    # Create the visualization
    plt.figure(figsize=(10, 6))
    plt.plot(quarters, scores, marker='o', linestyle='-', color='b', label='Quarterly Score')
    plt.axhline(y=industry_target, color='r', linestyle='--', label=f'Industry Target ({industry_target})')
    plt.title('Quarterly Patient Satisfaction Trend')
    plt.xlabel('Quarter')
    plt.ylabel('Satisfaction Score')
    plt.grid(True)
    plt.legend()
    plt.ylim(min(scores) - 1, max(scores) + 1)

    # Save the visualization
    plt.savefig('patient_satisfaction_trend.png')
    print("Visualization saved as 'patient_satisfaction_trend.png'")

if __name__ == '__main__':
    analyze_patient_satisfaction()
