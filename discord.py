import discord
import json
import requests
from datetime import datetime

webhook_url = "your web hook" 
username = input("replace username with targets ")  

user_id = "replace with targets"  
mention = f"<@{user_id}>"

current_time = datetime.now().strftime("%I:%M %p %Z on %B %d, %Y") 

data = {
    "content": mention, 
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
            "timestamp": datetime.utcnow().isoformat() + "Z" 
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
