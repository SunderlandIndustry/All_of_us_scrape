Self-made (and likley flawed) Scrape tool to pull publically avaialble genomic (SNV) information from the All of Us genomic repository

Explination is for the following script: All_of_us_w_rs.py

This does NOT access the database direclty, simply the publically available data anyone can scan. I used this to determine if there was going to be enough information usable for a genomic study: number of people with variants with clinically relevant changes. Changes deemed 'pathogenic', 'likely pathogenic', or 'risk factor'

Requires a .txt file (CPGs.txt) that containes one column of the genes of interest, such as TP53, BRACA2, etc.

The code will read each CPG from the file, one at a time, and use Google Chrome to go to https://databrowser.researchallofus.org/snvsindels/%s"%(CPG). Then it will apply the site's filtering system to limit by clinical relevance. Will then ask (Y/N) if the filtering is complete. Once confirmed Y, it will open all the individual varant drop-boxes (may take time depending on the number of variants). The code will then ask to confirm if all boxes are open. Upon 'Y' confimred, will copy the follwing info from each dropbox:

'Variant ID','Gene', 'Consequence','Variant Type','ClinVar Significance','Total Allele Count','Total Allele Number','Total Allele Frequency', 'Total Homozygote Count','African','African Allele Count','African Allele Number','African Allele Frequency','African Homozygote Count','East Asian','East Asian Allele Count','East Asian Allele Number','East Asian Allele Frequency','East Asian Homozygote Count','European','European Allele Count','European Allele Number','European Allele Frequency','European Homozygote Count','Latin American','Latin American Allele Count','Latin American Allele Number','Latin American Allele Frequency','Latin American Homozygote Count','Middle Eastern','Middle Eastern Allele Count','Middle Eastern Allele Number','Middle Eastern Allele Frequency','Middle Eastern Homozygote Count','South Asian','South Asian Allele Count','South Asian Allele Number','South Asian Allele Frequency','South Asian Homozygote Count','Remaining','Remaining Allele Count','Remaining Allele Number','Remaining Allele Frequency', 'Remaining Homozygote Count','rs_number'

The data will then be saved in a .csv file  BE SURE TO GO INTO THE CODE AND CHANGE THE FILEPATH AS THIS WAS ORIGINALLY SET FOR MY HOME SYSTEM.

After saved file, code will perform all steps again for the next CPG in the txt file




