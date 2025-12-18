from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from strands import Agent, tool
from strands_tools import calculator


# -------------------------
# Tools
# -------------------------
@tool
def weather_forecast(city: str, days: int = 3) -> str:
    return f"Weather forecast for {city} for the next {days} days."


# -------------------------
# FastAPI app
# -------------------------
app = FastAPI(title="Strands Streaming Agent")


class PromptRequest(BaseModel):
    prompt: str


@app.post("/stream")
async def stream_agent(request: PromptRequest):

    agent = Agent(
        model="anthropic.claude-3-5-sonnet-20241022-v2:0",
        tools=[calculator, weather_forecast],
        system_prompt=(
            "You are a helpful assistant.\n"
            "After using tools, ALWAYS explain the final answer to the user."
        ),
    )

    async def event_generator():
        yield "[agent started]\n\n"

        tool_outputs = []

        try:
            async for event in agent.stream_async(request.prompt):
                etype = event.get("type")

                if etype == "model_output":
                    yield event["data"] + "\n"

                elif etype == "tool_result":
                    tool_outputs.append(event["data"])
                    yield f"\n[tool result]\n{event['data']}\n"

                elif etype == "model_stop":
                    break

            # 🔴 FORCE FINAL SUMMARY (THIS IS THE FIX)
            if tool_outputs:
                summary_prompt = (
                    "Based on the following tool results, give a clear final answer:\n\n"
                    + "\n".join(tool_outputs)
                )

                final_response = agent(summary_prompt)
                yield "\n[final answer]\n"
                yield final_response + "\n"

        except Exception as e:
            yield f"\n[ERROR] {str(e)}\n"

        yield "\n[END]\n"

    return StreamingResponse(event_generator(), media_type="text/plain")
