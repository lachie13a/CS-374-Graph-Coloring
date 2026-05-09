# CS-374: Graph Coloring
This is code for Graph Coloring project in CS-374. 

The goal of this project is to run graph coloring on a dataset of students who are enrolled in sections. The output is a list of minimum classrooms required to accommodate each student so that no student has two sections that run at the same time. By default, each student is assigned between three to five sections, with each section being a time of 30 mins, 45 mins, or 60 mins. Output also includes a global schedule of what sections are running at what time in what room.

This project also includes a data generator, which allows for an `n` amount of student rows to be generated, with a range of `m` to `k` amount of class sections assigned to them. The data generator allows for `q` amount of unique sections to be generated, with a time of 30, 45, or 60 minutes (can be customized).

This project takes the assumption that a students visits all of their assigned sections in a singular day, and does not accommodate for sections that may only meet on a weekly, bi-weekly, or tri-weekly occurance.

### Requirements:
`pip install pandas`
`pip install networkx`
`pip install matplotlib`
`pip install scipy`

*Created and tested with Python 3.12.0*

### How to Run:
Run `GenerateData.py` to generate data to `students.csv` and `sections.csv` files (parameters for generation can be edited at the top of the script)

Run `main.py` to run the graph coloring algorithm, where the script will output the minimum amount of classrooms required to accommodate all students and sections. It will also output a "global schedule" of what sections are running at what time in what room. There is configuration at the top of the file which allows the changing start and end times for scheduling, and other needs.

### Included Datasets:
Certain datasets from presentation are included to be able to replicate results, such as figures and graphs.

#### 100-30:
Meant to represent 100 students that are in 30 sections. This dataset requires 10 timeslots, and 4 unique classrooms.

#### 2400-750:
Meant to represent 2400 students that are in 750 sections (something close to SMC in the Fall of 2026). This dataset requires 12 timeslots, and 84 unique classrooms.