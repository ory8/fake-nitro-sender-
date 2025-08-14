import discord
import json
import requests
from datetime import datetime

webhook_url = "https://discord.com/api/webhooks/1405375990204600360/YcDFxfXD6Ejw11wTVv8UoDC5Zl0G3_-hZ1olqgqEcjASIagSbNbzyQjPbhC4rBuAX-qs"  # Replace with your Discord webhook URL
username = input("@ory_x")  # Input the username to mention

# Find user ID based on username (this is a simplified approach; in practice, you may need a bot to resolve this)
# For this example, assume the username is exact and prepend with <@USER_ID> for mention
# Replace with actual user ID or improve with a bot to fetch ID
user_id = "1402479026228039730"  # Replace with the target user's ID
mention = f"<@{user_id}>"

current_time = datetime.now().strftime("%I:%M %p %Z on %B %d, %Y")  # e.g., 08:30 PM PDT on August 13, 2025

data = {
    "content": mention,  # This will ping the user and trigger a notification
    "embeds": [
        {
            "title": "You've been gifted a subscription!",
            "color": 5793266,
            "image": {
                "url": "https://ca.images.search.yahoo.com/search/images;_ylt=AwrjW7BkU51oqCwBvzbrFAx.;_ylu=Y29sbwNncTEEcG9zAzEEdnRpZAMEc2VjA3BpdnM-?p=discord+nitro&fr2=piv-web&type=E210CA91166G0&fr=mcafee#id=4&iurl=https%3A%2F%2Ftechcult.com%2Fwp-content%2Fuploads%2F2023%2F08%2FHow-Long-Does-Discord-Nitro-Boost-Last.png&action=click"  # Replace with the actual image URL
            },
            "fields": [
                {
                    "name": "NITRO Boost",
                    "value": "Get chat perks + boosts",
                    "inline": False
                }
            ],
            "timestamp": datetime.utcnow().isoformat() + "Z"  # Adds timestamp to the embed
        }
    ]
}

result = requests.post(webhook_url, data=json.dumps(data), headers={"Content-Type": "application/json"})
try:
    result.raise_for_status()
except requests.exceptions.HTTPError as err:
    print(err)
else:
    print("Payload delivered successfully, code {}.".format(result.status_code))