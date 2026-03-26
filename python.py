import pandas as pd

# -----------------------------------------------------------------------------------------------
# IMPORTING CSVs
claims = pd.read_csv("claims.csv")
members = pd.read_csv("members.csv")
providers = pd.read_csv("providers.csv")


# -----------------------------------------------------------------------------------------------
# MERGING DATASETS

# Merge members.csv and provider.csv
df_members_providers = claims.merge(members, on="Member_ID").merge(providers, on="Provider_ID")
df_members_providers.to_csv("members_providers", index=False) # Save to a new CSV


# Join claims with members on Member_ID
df_claims_members = claims.merge(members, on="Member_ID", how="left")
df_claims_members.to_csv("claims_members.csv", index=False) # Save to a new CSV


# -----------------------------------------------------------------------------------------------
# RUNNING TOTALS ON $PAID AND $CLAIM
import csv

claim_sum = 0
number_of_claims = 0

with open('claims.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        number_of_claims += 1
        claim_sum += int(row["Claim_Amount"])
    print(f'The number of claims the company has incurred: {number_of_claims} claims')
    print(f'With a total of: ${claim_sum}')

paid_sum = 0
number_of_paid = 0
with open('claims.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:

        if not int(row["Paid_Amount"]) == 0:
            number_of_paid += 1
        paid_sum += int(row["Paid_Amount"])

    print(f'\nThe number of claims that were paid out: {number_of_paid} claims')
    print(f'Resulted in a total paid amount of: ${paid_sum}')

# -----------------------------------------------------------------------------------------------
# PERCENTAGE AND AVERAGE CALCULATIONS
average_claim = claim_sum / number_of_claims
average_paid = paid_sum / number_of_claims
percent_paid_out = paid_sum / claim_sum * 100

print(f'\nThe average claim is: ${average_claim}/claim')
print(f'The average paid out is: ${average_paid}/payout')
print(f'The percent of amount of claims paid out is: {percent_paid_out:.4}%')
