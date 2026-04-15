--Pegar dados do Gaia
SELECT
    source_id,
    ra,
    dec,
    phot_g_mean_mag,

    phot_g_mean_mag -
    (
        -0.02704
        +0.01424*(phot_bp_mean_mag-phot_rp_mean_mag)
        -0.2156*POWER((phot_bp_mean_mag-phot_rp_mean_mag),2)
        +0.01426*POWER((phot_bp_mean_mag-phot_rp_mean_mag),3)
    ) AS V_mag,

    parallax,
    parallax_error,
    ruwe

FROM gaiadr3.gaia_source

WHERE CONTAINS(
    POINT('ICRS', ra, dec),
    CIRCLE('ICRS', 193.4125, -60.3617, 0.1)
)=1


--Pega todos os dados com 0.1° em torno das coordenadas: 193.4125, -60.3617

