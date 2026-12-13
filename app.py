"""Standalone synthetic portfolio demonstration."""
import json

def build_card(client, received, answered, target):
    if received < 0 or not 0 <= answered <= received or not 0 <= target <= 100:
        raise ValueError('Invalid operational metrics')
    rate = 100 * answered / received if received else None
    status = 'No volume' if rate is None else ('At target' if rate >= target else 'Below target')
    values = [('Received', str(received)), ('Answered', str(answered)), ('Answer rate', f'{rate:.1f}%' if rate is not None else 'N/A'), ('Status', status)]
    return {'cardsV2':[{'cardId':'hourly-demo','card':{'header':{'title':'Hourly operations','subtitle':client},'sections':[{'widgets':[{'decoratedText':{'topLabel':label,'text':value}} for label,value in values]}]}}]}

def demo(): return build_card('Demo Operations', 100, 92, 86)

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
