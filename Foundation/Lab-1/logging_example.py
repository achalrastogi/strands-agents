import logging
from strands import Agent, tool
from strands_tools import calculator


def setup_strands_logging(level=logging.INFO):
    logger = logging.getLogger("strands")
    logger.setLevel(level)

    handler = logging.StreamHandler()
    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s - %(message)s"
    )
    handler.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(handler)


@tool
def weather():
    return "sunny"


agent = Agent(
    model="anthropic.claude-3-5-sonnet-20241022-v2:0",
    tools=[calculator, weather],
)


if __name__ == "__main__":

    print("\n=== RUN 1: No logging ===")
    agent("Weather",  invocation_state={
        "stream": False
    })

    print("\n=== RUN 2: INFO logging ===")
    setup_strands_logging(logging.INFO)
    agent("Weather", invocation_state={
        "stream": False
    })

    print("\n=== RUN 3: DEBUG logging ===")
    setup_strands_logging(logging.DEBUG)
    agent("Weather", invocation_state={
        "stream": False
    })