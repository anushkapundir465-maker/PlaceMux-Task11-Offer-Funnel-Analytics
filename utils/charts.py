import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


def create_funnel_chart(stage_labels, values):
    return go.Figure(
        go.Funnel(
            y=stage_labels,
            x=values,
            textinfo="value+percent previous",
            marker={"color": ["#1f77b4", "#2ca02c", "#ff7f0e", "#9467bd", "#8c564b", "#e377c2", "#7f7f7f"]},
        )
    )


def create_bar_chart(data, x, y, title="", orientation="v", color=None):
    if orientation == "h":
        fig = px.bar(data, x=x, y=y, orientation="h", color=color)
    else:
        fig = px.bar(data, x=x, y=y, color=color)
    fig.update_layout(title_text=title, xaxis_title=None, yaxis_title=None, template="plotly_white")
    return fig


def create_line_chart(data, x, y, title=""):
    fig = px.line(data, x=x, y=y, markers=True)
    fig.update_layout(title_text=title, template="plotly_white", xaxis_title=None, yaxis_title=None)
    return fig


def create_pie_chart(data, names, values, title=""):
    fig = px.pie(data, names=names, values=values, title=title)
    fig.update_traces(textposition="inside", textinfo="percent+label")
    fig.update_layout(template="plotly_white")
    return fig


def create_histogram(data, x, title="", nbins=30):
    fig = px.histogram(data, x=x, nbins=nbins)
    fig.update_layout(title_text=title, template="plotly_white", xaxis_title=None, yaxis_title="Count")
    return fig


def create_box_plot(data, x, y, title=""):
    fig = px.box(data, x=x, y=y, points="outliers")
    fig.update_layout(title_text=title, template="plotly_white")
    return fig


def create_status_pie(labels, values, title=""):
    df = pd.DataFrame({"status": labels, "count": values})
    return create_pie_chart(df, "status", "count", title=title)
