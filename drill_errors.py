from datetime import date

# Explanation: six lines that each fail. Predict the error TYPE for each BEFORE running anything.
# TODO: run them one at a time, putting a # in front of each line after testing it, so the next one can run.

#int("abc")                                        #TypeError
#{"a": 1}["b"]                                     #KeyError
#date.fromisoformat(None)                          #TypeError
#max([])                                           #ValueError
#"5" + 3                                           #TypeError
#row = {"claim_id": "C-1"}; row["filed_on"]        #KeyError