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

![Algorithm Flowchart](./flowchart.jpg)

## Demo

### Normal Sorting

![Normal Sorting](./normal_sort.png)

### Zero Passengers

![Zero Passengers](./zero_passengers.png)

### Invalid Input

![Invalid Input](./invalid_input.png)

## Testing & Verification

The application was tested with normal inputs, edge cases, and invalid inputs to verify algorithm correctness, input validation, and interactive visualization.

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Already sorted data | Maintain the original order | Original order maintained | Pass |
| Reverse sorted data | Rearrange stops in descending order | Stops correctly rearranged | Pass |
| Equal passenger counts | Preserve the original relative order | Stable ordering maintained | Pass |
| Single bus stop | Return the original stop | Single stop correctly returned | Pass |
| All zero counts | No additional bus is needed | Correct recommendation displayed | Pass |
| Partial zero counts | Place zero-count stops at the end | Stops correctly ranked | Pass |
| Empty input | Display an error message | Error message displayed | Pass |
| Missing comma | Reject invalid input format | Format error displayed | Pass |
| Negative passenger count | Reject negative values | Error message displayed | Pass |
| Non-numeric passenger count | Reject non-numeric values | Error message displayed | Pass |
| Empty stop name | Reject empty stop names | Error message displayed | Pass |

## Demo

[Launch Application]((https://project-4k6s.onrender.com/)

### AI Acknowledgment

ChatGPT was used to assist with understanding Merge Sort, code development, debugging, Gradio integration, test case design, and project documentation

