# Author: Cullen Rance
# GitHub username: CRanc351
# Date: 08-14-2025
# Description: Takes Nobel Prize Winners year and category, references it to some list and returns a list of their
# surnames
# search_nobel.py
import json


def search_nobel(year, category):
    """
    Searches for Nobel Prize winners by year and category and returns a list of their surnames.

    Arguments:
        Year and Category for Nobel Prize winners.

    Function Returns:
        list: A sorted list of surnames for the Nobel Laureates
    """
    #We begin by opening the nobels.json file which has our list of nobel laureates, their prizes awarded by type and
    # What year it was awarded.
    # open is the command, we use with because it handles opening and closing the file efficiently. "r" is the read command
    # With also can use w for write, a for append or adding it to another file etc.
    # f means we are redefining that opened state of the file as f
    # date then takes that f read only state of the file and defines it as the variable data. We need the json.load part
    #because we want to convert it from the json format to a python format.
    with open('nobels.json', 'r') as f:
        data = json.load(f)

    surnames = []
# We start an empty list titled surnames as indicated by our brackets [].
# We then use a for loop next to go over each part of the 'prizes' data.
# So data is our json data, in it the uppermost level 'prizes' stores a bunch of data formatted like a dictionary. Each
# Entry defined as a dictionary entry. Note to self: Prize is just each singular entry in the dictionary and python uses
# the for loop to go through each part of the data efficiently. You could call it whatever but the point is that it's
# each entry in our 'prizes' data.
# We then apply several filters like 'year' and 'category'. If they match what we've entered with what's in the data
# then it checks for surname  in the laureate entry of the prize part,
# if there is one it appends it to the empty surnames list we established before.
# We then return a sorted or alphabetized list of the surnames. and we're done.
    for prize in data['prizes']:
        if prize['year'] == year and prize['category'] == category:
            for laureate in prize['laureates']:
                if 'surname' in laureate:
                    surnames.append(laureate['surname'])

    return sorted(surnames)