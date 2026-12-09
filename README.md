# Bus Stop Crowd Ranking

A Python-based interactive Merge Sort visualization，for ranking campus shuttle stops by passenger count.

## Chosen Problem

Campus shuttle stops may have different numbers of waiting passengers. When an additional shuttle is available, it is important to identify which stop should receive priority.

This application ranks bus stops by their passenger counts in descending order and recommends the stop with the highest number of waiting passengers.

## Chosen Algorithm: Merge Sort
Because it's efficient for sorting large datasets and it does not require the original data to be sorted.

### Time Complexity
Best case: O(n log n)
Average case: O(n log n)
Worst case: O(n log n)

## Sorting Visualization

The application uses Matplotlib to visualize the
sorting process and Gradio to provide an interactive
web interface.

## Problem Breakdown & Computational Thinking

### Decomposition

The problem is divided into several smaller tasks:

Receive and validate user input.
Convert input into a nested list.
Divide the list into smaller sublists.
Compare and merge bus stops by passenger count.
Record each sorting step.
Display the final ranking and sorting process.

### Pattern Recognition

Merge Sort repeatedly performs the same operations:

Divide a list into two smaller sublists.
Continue dividing until each sublist contains only one element.
Compare passenger counts from two sorted sublists.
Select the stop with the higher passenger count.
Merge the remaining elements.

### Abstraction

Each bus stop is represented by a list containing
two elements:

[stop name, passenger count]

The stop name is stored as a string, and the passenger count is stored as an integer.

### Algorithm Design
Input:
The user enters bus stop names and passenger counts.

Processing:
Validate the input.
Convert the input into a nested list.
Apply Merge Sort in descending order.
Record intermediate sorting operations.
Identify the stop with the highest passenger count.

Output:
Display the sorted bus stop list.
Display the final ranking chart.
Allow the user to inspect sorting steps using an interactive slider.

## Flowchart

![Algorithm Flowchart](flowchart.JPG)

## Demo

### Normal Sorting

![Normal Sorting](screenshots/normal_sort.png)

### Zero Passengers

![Zero Passengers](screenshots/zero_passengers.png)

### Invalid Input

![Invalid Input](screenshots/invalid_input.png)
