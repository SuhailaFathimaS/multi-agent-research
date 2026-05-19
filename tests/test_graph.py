import pytest
from graph.workflow import app


def test_graph_compiles():
    assert app is not None
    print("Graph compiled successfully.")
