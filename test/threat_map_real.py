import requests
import json
url = 'https://threatmap-api.checkpoint.com/ThreatMap/api/feed'

headers = {
    'Accept': 'text/event-stream',
    'Accept-Language': 'en-US,en;q=0.9,en-IN;q=0.8',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'DNT': '1',
    'Origin': 'https://threatmap.checkpoint.com',
    'Referer': 'https://threatmap.checkpoint.com/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-site',
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Chromium";v="128", "Not;A=Brand";v="24", "Google Chrome";v="128"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Linux"'
}

try:
    with requests.get(url, headers=headers, stream=True) as response:
        ## print("Streaming data... Press Ctrl+C to stop.")
        for line in response.iter_lines():
            if line:
                decoded_line = line.decode('utf-8')
                
                # Check if the line contains JSON data starting with 'data:'
                if "data:" in decoded_line:
                    # Extract the JSON part after 'data:'
                    json_string = decoded_line.split("data:")[1].strip()
                    
                    try:
                        # Parse the extracted JSON
                        json_data = json.loads(json_string)
                        ## print(json_data)  # Process the JSON data
                    except json.JSONDecodeError:
                        ## print("Malformed JSON or error in decoding")


except KeyboardInterrupt:
    ## print("Stream interrupted by user.")
except Exception as e:
    ## print(f"An error occurred: {e}")
