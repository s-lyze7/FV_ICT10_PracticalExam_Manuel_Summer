from pyscript import document, display
import numpy as np
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)
import matplotlib.pyplot as plt 
#assigmment names and score
assignments = ["Drill 1","Drill 2","Seatwork 1","Seatwork 2","Skills Test","Quarter Project"]
scores = [0, 0, 0, 0, 0, 0]

#save scores
def save_score(event):
    selected_assignment = document.getElementById("assignment").value
    value = document.getElementById("score").value
#check if it is empty
    if value == "":
        document.getElementById("output").innerHTML = "Enter your score first."
        return
    
    score_num = int(value)
    index = assignments.index(selected_assignment)
    scores[index] = score_num
#to save score
    document.getElementById("output").innerHTML = (
        f"{selected_assignment}: {score_num} score saved."
    )
#to show graph
def show_graph(event):
    document.getElementById("graph").innerHTML = ""

    plt.close()
    plt.figure(figsize=(6, 4))
    plt.plot(assignments, scores, marker="o")
    plt.title("Student Scores")
    plt.xlabel("Assignments")
    plt.ylabel("Score")
    plt.ylim(0, 100)
    plt.grid(True)
    display(plt, target="graph")