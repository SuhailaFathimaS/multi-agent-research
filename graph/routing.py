import os

MAX_ITERATIONS = int(os.getenv("MAX_ITERATIONS", 3))


def critique_router(state):
    revision_needed = state.get("revision_needed", False)
    iteration_count = state.get("iteration_count", 0)

    if revision_needed and iteration_count < MAX_ITERATIONS:
        return "writer_node"
    return "finalize_node"
