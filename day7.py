import mne

sample_data_folder = mne.datasets.sample.data_path()
sample_raw_data_file = sample_data_folder / "MEG" / "sample" / "sample_audvis_raw.fif"
raw =mne.io.read_raw_fif(sample_raw_data_file, preload=True)

raw_eeg =raw.copy().pick_types(meg=False,eeg=True)
raw_eeg_filtered =raw_eeg.copy().filter(1,100)

psd =raw_eeg_filtered.compute_psd()
psds,freqs =psd.get_data(return_freqs=True)

data =raw_eeg_filtered.get_data()

def get_band_power(psds, freqs, low, high):
    band_mask = (freqs >= low) & (freqs <= high)
    band_power = psds[:, band_mask].mean()
    return band_power
# alpha_mask = (freqs >= 8) & (freqs <= 13)
# beta_mask = (freqs >= 13) & (freqs <= 30)

# alpha_power =psds[:,alpha_mask].mean()
# beta_power =psds[:,beta_mask].mean()

alpha_power = get_band_power(psds, freqs, 8, 13)
beta_power = get_band_power(psds, freqs, 13, 30)

focus_score =beta_power/alpha_power

print("Focus score:", focus_score)
