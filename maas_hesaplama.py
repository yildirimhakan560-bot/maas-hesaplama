import streamlit as st

# Sayfa Ayarlari
st.set_page_config(page_title="Sade Maas Hesaplama Motoru", layout="centered")

st.title("📊 Sadeleştirilmiş Maas Hesaplama Uygulamasi")
st.write("Vergi dilimleri kaldirildi. Sadece temel kazanclar ve kesintiler uzerinden net tutar hesaplanir.")

# 1. GIRDILER
st.header("1. Personel Kazanc ve Kesinti Bilgileri")

col1, col2 = st.columns(2)

with col1:
    st.subheader("💰 Kazanclar")
    brut_maas = st.number_input("Aylik Temel Maas (TL)", min_value=0.0, value=45000.0, step=500.0)
    calisilan_gun = st.number_input("Calisilan Gun Sayisi", min_value=1, max_value=30, value=30, step=1)
    mesai_50_saat = st.number_input("%50 Fazla Mesai (Saat)", min_value=0, value=0, step=1)
    mesai_100_saat = st.number_input("%100 Fazla Mesai (Saat)", min_value=0, value=0, step=1)
    ikramiye_prim = st.number_input("Ikramiye / Prim (TL)", min_value=0.0, value=0.0, step=100.0)

with col2:
    st.subheader("💸 Borc & Kesintiler")
    taksitli_borc = st.number_input("Taksitli Borc Odemesi (TL)", min_value=0.0, value=0.0, step=100.0)
    avans = st.number_input("Alinan Avans (TL)", min_value=0.0, value=0.0, step=100.0)
    ilac_kesintisi = st.number_input("Ilac / Diger Kesintiler (TL)", min_value=0.0, value=0.0, step=10.0)
    sgk_kesintisi_var_mi = st.selectbox("SGK/Issizlik Kesintisi (%15) Olsun mu?", ["Hayir", "Evet"], index=0)
    bes_kesintisi_var_mi = st.selectbox("BES Kesintisi (%3) Olsun mu?", ["Hayir", "Evet"], index=0)

# 2. HESAPLAMA MOTORU

# --- GUN BAZLI MAAS HESAPLAMA ---
# Eger 30 gunden az calistiysa maasi gun sayisina gore oranliyoruz
hak_edilen_temel_maas = (brut_maas / 30.0) * calisilan_gun

# Mesai Saat Ucreti Hesaplama (Gunluk hakedilen brut uzerinden standart 225 saate oranlama)
saatlik_ucret = brut_maas / 225.0
mesai_50_kazanc = mesai_50_saat * (saatlik_ucret * 1.5)
mesai_100_kazanc = mesai_100_saat * (saatlik_ucret * 2.0)
toplam_mesai_kazanci = mesai_50_kazanc + mesai_100_kazanc

# Toplam Kazanc (Gunluk maas + mesailer + ek odemeler)
toplam_kazanc = hak_edilen_temel_maas + toplam_mesai_kazanci + ikramiye_prim

# Istege Bagli Yasal Kesintiler (SGK ve BES)
toplam_yasal_kesinti = 0.0

if sgk_kesintisi_var_mi == "Evet":
    toplam_yasal_kesinti += toplam_kazanc * 0.15  # %14 SGK + %1 Issizlik

if bes_kesintisi_var_mi == "Evet":
    toplam_yasal_kesinti += hak_edilen_temel_maas * 0.03  # %3 BES

# Yasal Kesintiler Sonrasi Net
yasal_net_maas = toplam_kazanc - toplam_yasal_kesinti

# Firma Ici Kesintilerin Dusulmesi
toplam_firma_ici_kesinti = taksitli_borc + avans + ilac_kesintisi
net_odenen_tutar = max(0.0, yasal_net_maas - toplam_firma_ici_kesinti)


# 3. CIKTILAR
st.header("2. Hesaplama Sonuclari")

st.success(f"### 🎯 Bankaya Yatacak (Net Odenen): {net_odenen_tutar:,.2f} TL")

c1, c2, c3 = st.columns(3)
c1.metric(label="Toplam Kazanc", value=f"{toplam_kazanc:,.2f} TL")
c2.metric(label="Kurumsal/Yasal Kesintiler", value=f"{toplam_yasal_kesinti:,.2f} TL", delta="-", delta_color="inverse")
c3.metric(label="Borc ve Avans Kesintisi", value=f"{toplam_firma_ici_kesinti:,.2f} TL", delta="-", delta_color="inverse")

st.divider()

# Detay Tablosu
st.subheader("📋 Detayli Hesap Cetveli")
col_left, col_right = st.columns(2)

with col_left:
    st.markdown("**Kazanc Kalemleri**")
    st.write(f"- Temel Maas (30 Gunluk): {brut_maas:,.2f} TL")
    st.write(f"- **Hak Edilen Maas ({calisilan_gun} Gunluk):** {hak_edilen_temel_maas:,.2f} TL")
    st.write(f"- %50 Mesai Kazanci: {mesai_50_kazanc:,.2f} TL")
    st.write(f"- %100 Mesai Kazanci: {mesai_100_kazanc:,.2f} TL")
    st.write(f"- Prim / Ikramiye: {ikramiye_prim:,.2f} TL")

with col_right:
    st.markdown("**Kesinti Detaylari**")
    st.write(f"- Taksitli Borc: {taksitli_borc:,.2f} TL")
    st.write(f"- Alinan Avans: {avans:,.2f} TL")
    st.write(f"- Ilac Kesintisi: {ilac_kesintisi:,.2f} TL")
    st.write(f"- Yasal SGK/BES Kesintisi: {toplam_yasal_kesinti:,.2f} TL")