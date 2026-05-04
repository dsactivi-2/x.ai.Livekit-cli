from livekit.agents import Agent, AgentSession, AgentServer, cli
from livekit.agents import function_tool
from livekit.plugins import xai
from dotenv import load_dotenv

load_dotenv()

@function_tool
async def book_appointment(name: str, time: str, phone: str = None):
    """Buche einen Termin für den Kunden"""
    print(f"📅 Termin gebucht: {name} um {time}")
    return f"Termin für {name} um {time} wurde gebucht."

class TelesalesAgent(Agent):
    def __init__(self):
        super().__init__(
            instructions="""Du bist ein professioneller deutscher Telesales-Agent. 
            Sprich natürlich, freundlich und überzeugend auf Deutsch. 
            Höre aktiv zu, stelle Fragen, handle Einwände und versuche einen Termin zu vereinbaren.""",
            tools=[book_appointment]
        )

server = AgentServer()

@server.rtc_session()
async def handler(ctx):
    session = AgentSession(
        llm=xai.realtime.RealtimeModel(
            model="grok-voice-think-fast-1.0",
            voice="sal"
        )
    )
    await session.start(room=ctx.room, agent=TelesalesAgent())

if __name__ == "__main__":
    cli.run_app(server)
