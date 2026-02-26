from bs4 import BeautifulSoup
import re
import requests

pronouns = {"he|him|his": 'm', "she|her|hers": 'f', "they": 'u'}
headers = {'user-agent': 
    'MTG - Data Project (Cecelia Auerswald2) (ccv4xb@virginia.edu)', 
    'Accept': 'application/json'}
root = 'https://mtg.fandom.com/api.php?'

alt_roots = {
    'HBG': 'https://forgottenrealms.fandom.com/api.php?',
    'AFR': 'https://forgottenrealms.fandom.com/api.php?',
    'TLA': 'https://avatar.fandom.com/api.php?',
    'TLE': 'https://avatar.fandom.com/api.php?',
    'LTR': 'https://lotr.fandom.com/api.php?',
    'FIN': 'https://finalfantasy.fandom.com/api.php?'
}

def estimate_character_gender(character, suppress_print=True):
    exp = character['first_expansion']
    if exp in alt_roots.keys():
        if not suppress_print: print(f"Using alternate root for {exp}")
        wiki_root = alt_roots[exp]
    else:
        wiki_root = root
    page_html = get_wiki_page(character['proper_name'], wiki_root, suppress_print=suppress_print)
    description = get_description(page_html, suppress_print=suppress_print)
    gender = estimate_gender_from_description(description, suppress_print=suppress_print)
    return gender

def get_wiki_page(name, wiki_root, suppress_print=True):
    '''
    name: string
    returns: string
    suppress_print: boolean

    Returns the html of the wiki page for an MTG character. 
    
    If suppress_print is False, outputs will be printed along the way. Use for testing.
    '''

    # Search by character name in MTG Wiki and get first page
    params = {
        'action': 'opensearch',
        'search': name,
        'limit': 10,
        'format': 'json'
    }
    r = requests.get(wiki_root, params=params, headers=headers)
    if r.status_code != 200:
        r.raise_for_status()
    
    data = r.json()
    page_name = data[1][0] if data[1] else None
    if not suppress_print: print(f"Page: {page_name}")
    
    if not page_name or not (name in page_name):
        # the page name could not be found or the wrong page was found
        raise Exception(f"Failed to get page for {name} because the page name could not be found or the wrong page was found.")

    # Get page html
    params = {
        'action': 'parse',
        'page': page_name,
        'format': 'json'
    }

    r = requests.get(wiki_root, params=params, headers=headers)
    
    if r.status_code != 200:
        raise Exception(f"Failed to get page: {page_name}")

    data = r.json()

    try:
        return data['parse']['text']['*']
    except KeyError:
        raise KeyError(f"Failed to get page: {page_name} for {name} because the page html could not be found.")


def get_description(page_html, suppress_print=True):
    '''
    pagt_html: string
    returns: string
    suppress_print: boolean


    Returns the first 3 paragraphs of the description of the character in the html.

    If suppress_print is False, outputs will be printed along the way. Use for testing.
    '''

    soup = BeautifulSoup(page_html, 'html.parser')

    # search for the bolded character name at the start of the page
    elem = soup.find_all('b')[0].parent
    description = ""

    for i in range(3):
        try:
            description += elem.text
            elem = elem.find_next_sibling('p')
        except AttributeError:
            break
    if not suppress_print: 
        trim_des = re.sub('\n', ' ', description)
        trim_des = re.sub('\t', ' ', trim_des)
        trim_des = re.sub(' +', ' ', trim_des)
        print(f"Description: {trim_des}")
    return description

def estimate_gender_from_description(description, suppress_print=True):
    '''
    description: string
    returns: string
    suppress_print: boolean

    Returns the estimated gender of the character based on the most commonly used pronouns in their description.
    
    If suppress_print is False, outputs will be printed along the way. Use for testing.
    '''

    r = "[ .!?',-]+(she|her|hers)+[ .!?',-]"
    re.findall(r, description)

    counts = {p: len(re.findall(f'(?i)[ .!?\',-]+({p})+[ .!?\',-]', description)) for p in pronouns.keys()}
    if not suppress_print: print(f"Pronoun Counts: {counts}")
    max_count = max(counts.values())
    most_common_pronoun = [pronoun for pronoun, count in counts.items() if count == max_count]
    return pronouns[most_common_pronoun[0]] if most_common_pronoun else None