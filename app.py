import os
import gradio as gr
import matplotlib.pyplot as plt

def merge(left, right, step):
    i = 0
    j = 0
    result = []

    while i < len(left) and j < len(right):

        step.append({
        "action": "Compare",
        "data": [left[i], right[j]],
        "message": f"Comparing {left[i][0]} ({left[i][1]}) and {right[j][0]} ({right[j][1]})"
        })

        if left[i][1] >= right[j][1]:
            selected = left[i]
            result.append(selected)
            i += 1
        else:
            selected = right[j]
            result.append(selected)
            j += 1

        step.append({
        "action": "Merge",
        "data": result.copy(),
        "message": f"Adding {selected[0]} ({selected[1]}) to the result"
        })

    while i < len(left):
        selected = left[i]
        result.append(selected)
        i += 1
        step.append({
        "action": "Merge",
        "data": result.copy(),
        "message": f"Adding {selected[0]} ({selected[1]}) to the result"
})

    while j < len(right):
        selected = right[j]
        result.append(selected)
        j += 1
        step.append({
        "action": "Merge",
        "data": result.copy(),
        "message": f"Adding {selected[0]} ({selected[1]}) to the result"
})

    return result

def merge_sort(stops,step):

    if len(stops) <= 1:
         step.append({
        "action": "Base Case",
        "data": stops.copy(),
        "message": "No further splitting needed"
        })
         return stops

    step.append({
        "action": "Split",
        "data": stops.copy(),
        "message": "Splitting the list"
        })

    mid = len(stops) // 2

    left = stops[:mid]
    right = stops[mid:]

    left = merge_sort(left, step)
    right = merge_sort(right, step)

    return merge(left, right, step)

def get_input(text):
    stop = []

    if text.strip() == "":
        raise gr.Error("Please enter bus stop data.")

    lines = text.strip().split("\n")

    for i in range(len(lines)):
        parts = lines[i].split(",")

        if len(parts) != 2:
            raise gr.Error(f"Line {i + 1}: Invalid format.")

        name = parts[0].strip()
        count = parts[1].strip()

        if name == "":
            raise gr.Error("Bus stop name cannot be empty.")

        if count.isascii() and count.isdigit():
            count = int(count)
        else:
            raise gr.Error("Invalid passenger count.")

        stop.append([name, count])

    return stop

def draw_chart(data, action, message):
    names = []
    counts = []

    for i in range(len(data)):
        names.append(data[i][0])
        counts.append(data[i][1])

    if action == "Split":
        color = "tab:blue"
    elif action == "Base Case":
        color = "tab:orange"
    elif action == "Compare":
        color = "tab:purple"
    else:
        color = "tab:green"

    fig, ax = plt.subplots()

    ax.bar(names, counts, color=color)
    ax.set_title(action + "\n" + message)
    ax.set_xlabel("Bus Stops")
    ax.set_ylabel("Waiting Passengers")

    plt.close(fig)

    return fig

def run_sort(text):
    stops = get_input(text)

    step = []
    result = merge_sort(stops, step)

    if result[0][1] == 0:
        recommendation = "No additional bus is needed."
    else:
        recommendation = f"Priority bus stop: {result[0][0]}. Waiting passengers: {result[0][1]}."

    chart = draw_chart(
        result,
        "Final Result",
        "Sorting completed"
    )

    return result, chart, step.copy(), gr.Slider(
        minimum=0,
        maximum=max(1, len(step) - 1),
        value=0,
        step=1,
        interactive=True
    ), recommendation

def show_step(index, records):
    index = int(index)

    if index < 0 or index >= len(records):
        return None

    current = records[index]

    return draw_chart(
        current["data"],
        current["action"],
        current["message"]
    )

with gr.Blocks() as app:

    gr.Markdown("# Bus Stop Crowd Ranking")

    text = gr.Textbox(
        lines=5,
        label="Bus Stop Data"
    )

    button = gr.Button("Start Sorting")

    result = gr.JSON(label="Sorted Result")

    chart = gr.Plot(label="Ranking Chart")

    recommendation = gr.Textbox(
    label="Shuttle Recommendation",
    interactive=False)

    records = gr.State([])

    slider = gr.Slider(
        minimum=0,
        maximum=1,
        step=1,
        value=0,
        label="Sorting Step",
        interactive=False
    )

    step_chart = gr.Plot(label="Sorting Process")

    button.click(
    fn=run_sort,
    inputs=text,
    outputs=[result, chart, records, slider, recommendation]
    )

    slider.change(
        fn=show_step,
        inputs=[slider, records],
        outputs=step_chart
    )

app.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 10000))
)