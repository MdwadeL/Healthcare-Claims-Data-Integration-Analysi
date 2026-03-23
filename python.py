import pandas as pd

claims = pd.read_csv("claims.csv")
members = pd.read_csv("members.csv")
providers = pd.read_csv("providers.csv")



# Merge members and providers
df_members_providers = claims.merge(members, on="Member_ID").merge(providers, on="Provider_ID")
# Save dataset
df_members_providers.to_csv("members_providers", index=False)



# Join claims with members on Member_ID
df_claims_members = claims.merge(members, on="Member_ID", how="left")
# Save to a new CSV
df_claims_members.to_csv("claims_members.csv", index=False)

