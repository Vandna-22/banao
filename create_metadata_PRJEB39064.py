import pandas as pd

# Read the input CSV
input_file = '/home/vandna/metadata/PRJEB39064.csv'
df = pd.read_csv(input_file)

# Create the metadata dataframe
metadata = pd.DataFrame()

# Map columns
metadata['Sample-id'] = df['Run']

# Define function to map disease status
def get_disease_status(row):
    status = row['host_disease_status']
    sample_name = str(row['Sample_name']).lower()
    
    if status == 'Health' or 'normal' in sample_name:
        return 'Control'
    elif status == 'OVH' or 'nrvh' in sample_name:
        return 'OVM' # OVM or OVH based on previous conversation
    elif status == 'OSCC' or 'oscc' in sample_name:
        return 'OSCC'
    return status

metadata['Disease_status'] = df.apply(get_disease_status, axis=1)

# Sample_type is saliva based on dataset
metadata['Sample_type'] = 'saliva'

# Geo location is Taiwan
metadata['Geo location'] = 'Taiwan'

# Save as CSV
output_path = '/home/vandna/metadata/PRJEB39064-metadata.csv'
metadata.to_csv(output_path, index=False)

print(f"Metadata file created at {output_path}")
print(metadata.head())
print("\nUnique Disease_status values:")
print(metadata['Disease_status'].unique())
