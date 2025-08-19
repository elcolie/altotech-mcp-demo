"""
FastMCP quickstart example.

cd to the `examples/snippets/clients` directory and run:
    uv run server fastmcp_quickstart stdio
"""
import requests
from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def get_historical_sensor_data(room_id: int=101) -> dict:
    """GET historical sensor data of given room id."""
    url = f"http://localhost:8000/api/rooms/{room_id}/data/"
    print(f"Given room_id is: {room_id}")
    response = requests.get(url)
    return response.json()

@mcp.tool()
def get_energy_summary(
    hotel_id: int = 1,
    resolution: str = "1hour",
    subsystem: str = "ac",
    start_time: str = "2024-01-01T00:00:00",
    end_time: str = "2024-01-01T23:59:59",
    file_format: str = "csv"
) -> object:
    """Get energy summary in CSV file response.

    Args:
        hotel_id: Hotel ID (default: 1)
        resolution: Time resolution - '1hour', '1day', or '1month' (default: '1hour')
        subsystem: Energy subsystem - 'ac', 'lighting', or 'plug_load' (default: 'ac')
        start_time: Start datetime in ISO format (default: '2024-01-01T00:00:00')
        end_time: End datetime in ISO format (default: '2024-01-01T23:59:59')
        file_format: File format default is "csv"
    """
    url = f"http://localhost:8000/api/hotels/{hotel_id}/energy-summary/"

    params = {
        "resolution": resolution,
        "subsystem": subsystem,
        "start_time": start_time,
        "end_time": end_time,
        "file_format": file_format
    }

    print(f"Getting energy summary for hotel {hotel_id}")
    print(f"Parameters: {params}")

    response = requests.get(url, params=params)
    return response.json()


if __name__ == "__main__":
    mcp.run()
