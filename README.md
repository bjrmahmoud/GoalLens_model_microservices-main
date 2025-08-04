# GoalLens - Phase 0: Phase 0: Model Creation and Exploitation

## 🚀 Introduction
Phase 0 serves as the foundation of the project, with the goal of developing a robust AI model capable of detecting and tracking players, referees, and footballs in video footage using the YOLO framework. This phase involves training the model to optimize its performance for accuracy and reliability, ensuring that it can handle various football-related scenarios in the video data.

In addition to detection, Phase 0 also focuses on classifying players into teams by leveraging K-means clustering for pixel segmentation based on the colors of their jerseys. This classification enables the calculation of key metrics, such as a team’s ball possession percentage during a match. To further enhance the analysis, optical flow techniques are used to estimate camera movement between frames, ensuring precise tracking of player movements. Perspective transformation is applied to account for scene depth and perspective, allowing for measurements of player movements in real-world units (meters) instead of pixels.

Key outputs of this phase include calculating players' speeds, distances covered, and team-specific ball acquisition metrics. These calculations provide foundational data to validate the core functionalities of the system and set the stage for the success of future project phases.

The resulting model and analysis were integrated into a set of microservices, which were developed using Flask, a lightweight web framework. Flask plays a crucial role in this phase by providing the infrastructure to deploy the AI model in a scalable and modular way. Each microservice handles specific tasks related to video analysis, such as detecting and tracking entities, performing clustering, and calculating key metrics. Flask’s flexibility and simplicity allow for easy communication between the microservices and enable smooth integration with the model, making it ready for use in later phases of the project.

![Project Overview](assets/overview.png)

## **Overview**  
This phase establishes the core AI model that powers the project, enabling the detection and tracking of players, referees, and the football in match videos. The main goals were:  
- Building and training the model using YOLO for object detection.  
- Developing additional functionalities for handling edge cases like ball occlusion.  
- Preparing the model for integration into microservices for scalability.  

## **Goals**  
1. Train an accurate object detection model for football analysis.  
2. Handle challenges like object occlusion or undetected frames.  
3. Build a modular system that can be reused and scaled in later phases.  

## 🛠️ Modules Used
The following modules are used in this project:
- YOLO: AI object detection model (You Only Live Once)
- Kmeans: Pixel segmentation and clustering to detect t-shirt color
- Optical Flow: Measure camera movement
- Perspective Transformation: Represent scene depth and perspective
- Speed and distance calculation per player
- Python: Core programming language for development.
- Flask: A lightweight Python web framework used to create scalable APIs and microservices.

## 👨‍💻 Trained Models
- [Trained Yolo v5](https://drive.google.com/file/d/1ZCQaEo2hT4gLpvfl1GmvRP9S6fjODzs-/view?usp=sharing)

## 📦 Requirements
To run this project, you need to have the following requirements installed:
- Python 3.x
- ultralytics
- supervision
- OpenCV
- NumPy
- Matplotlib
- Pandas
- Flask

## 🚀 How to Run

### 1. Clone the Repository

Start by cloning the repository to your local machine:

```bash
git clone https://github.com/your-username/GoalLens_model_microservices.git
cd GoalLens_model_microservices
```

### 2. Install Dependencies

You need to install the necessary dependencies. First, ensure you have Python 3.8 or higher. Then, run the following command to install required libraries:

```bash
pip install -r requirements.txt
```

### 3. Run the Flask Application
Run the Flask app with the following command:

```bash
python main.py
```
This will start the web server on http://localhost:5000.

### 4. Access the Application
After running the Flask app, open your browser and go to:
http://localhost:5000
You should be able to upload videos and see the results after processing.

## 📜 License

This project is licensed under the MIT License. Feel free to use and modify it for your own projects.

## 🙌 Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue.

## 📧 Contact

If you have any questions or need further assistance, feel free to reach out:

- **Email:** mahmoud.boujir0@gmail.com
- **GitHub:** https://github.com/bjrmahmoud