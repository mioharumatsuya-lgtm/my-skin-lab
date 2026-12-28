# 商品データ
# urlがある商品はリンクを表示
# urlがNoneの商品は「データがありません」と表示

products = {

    # -------------------------
    # 乾燥肌
    # -------------------------
    "dry": {

        "toner": [
            {
                "name": "キュレル 20日間トライアルセット しっとり",
                "description": "化粧水・乳液のお試しセット",
                "url": "https://amzn.asia/d/0ajVF38V",
                "link_text": "Amazonでお試しセットを見る",
            },
            {
                "name": "FANCL モイストリファイン 化粧液・乳液セット",
                "description": "約1か月分のお試しセット",          
                "url": "https://amzn.asia/d/0dCTGTP5",
                "link_text": "Amazonでお試しセットを見る",
            },
            {
                "name": "肌ラボ　白潤プレミアム",
                "description": "お試し商品の情報は未確認",
                "url": "https://www.amazon.co.jp/%E3%80%90%E5%8C%BB%E8%96%AC%E9%83%A8%E5%A4%96%E5%93%81%E3%80%91%E8%82%8C%E3%83%A9%E3%83%9C-%E7%99%BD%E6%BD%A4%E3%83%97%E3%83%AC%E3%83%9F%E3%82%A2%E3%83%A0-%E8%96%AC%E7%94%A8%E6%B5%B8%E9%80%8F%E7%BE%8E%E7%99%BD%E5%8C%96%E7%B2%A7%E6%B0%B4-170mL-%E6%A5%B5%E6%BD%A4%E3%82%B5%E3%82%B7%E3%82%A7%E3%83%83%E3%83%88%E4%BB%98/dp/B0C6584NWH/ref=sr_1_3?__mk_ja_JP=%E3%82%AB%E3%82%BF%E3%82%AB%E3%83%8A&crid=3VV1WT0ZZFPNH&dib=eyJ2IjoiMSJ9.zdR2ljiGPnOMGyb0W2a-OChAThrn45NndwatnXuSmy2qgbEqnV4nxqZ87y4FBqHbnA4sJYXYAomXbFbXdIiaKvNNvpfKexuJf45jBGwihiVwDmOOeFszpHqkmKFaSM2FWXGIdB2CKJkTUk-Ubckqfo794d16IAsWcb-D9o17C5-_JnJmEx1CR6s73xPhmWE0P_4DZDWDBJlyUY0Lvwv-mgvPWDoY_6SZ7IsbfOYZXkaJJ6t0UMdxdew8dYowXjGWZJybMKidgfmJrDkRJ4BpC5aJyHcsMQzasfRhxui72Kg.72XCSAwOWnHhy03uTGh9m7fLa1DNZeaCnQRTaI69yQI&dib_tag=se&keywords=%E7%99%BD%E6%BD%A4%2B%E3%81%8A%E8%A9%A6%E3%81%97&qid=1798444572&sprefix=%E7%99%BD%E6%BD%A4%2B%E3%81%8A%E8%A9%A6%E3%81%97%2Caps%2C333&sr=8-3&th=1",
                "link_text": "Amazonで商品をみる",
            },
        ],

        "serum": [
            {
                "name": "skinimalist グラナアンプル",
                "description": "お試し商品の情報は未確認",               
                "url": "https://www.beautygarage.jp/p/206573?srsltid=AY6E960nKXJP0CZQ-4o3rCtWyQjaN-b_jZPi3zaWuki7VPt8o04b0xK9",
                "link_text": "Beauty Garageで商品をみる",
            },
            {
                "name": "Anua PDRNヒアルロン酸カプセル100セラム",
                "description": "PDRN 2STEPトライアルキット",
                "url": "https://anuashop.jp/products/pdrn-trial?srsltid=AY6E960mPl3F_sajZvywvs8NRocv_2vjYPZtwCjKQSaqM7Xh9ehjU6Xo",
                "link_text": "Anua公式HPで商品をみる",
            },
            {
                "name": "COSRX 美容液",
                "description": "お試し商品の情報は未確認",
                "url":"https://www.qoo10.jp/shop/cosrx?jaehuid=Q107702481&gad_source=1&gad_campaignid=23925568737&gbraid=0AAAAADEpBDz8ihI-nrUUgHLWZdJCeh8yf&gclid=Cj0KCQiArsjZBhCbARIsAIeuNol01_Wa4wsxOtLqNpNTP4HknYCRcHT-XWPOGxEtq0X5QH4wlWngo08aAhq4EALw_wcB",
                "link_text": "Qoo10で商品をみる",
            },
        ],

        "cleansing": [],
    },

    # -------------------------
    # 混合肌・さっぱり
    # -------------------------
    "combination_fresh": {

        "cleansing": [
            {
                "name": "CLAYGE ポアスムージングクレンジングバーム",
                "description": "お試し商品の情報は未確認",
                "url":"https://www.amazon.co.jp/CLAYGE-%E3%82%AF%E3%83%AC%E3%83%BC%E3%82%B8%E3%83%A5-%E3%83%9D%E3%82%A2%E3%82%B9%E3%83%A0%E3%83%BC%E3%82%B8%E3%83%B3%E3%82%B0-%E3%82%AF%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%B3%E3%82%B0%E3%83%90%E3%83%BC%E3%83%A0-%E3%83%A1%E3%82%A4%E3%82%AF%E8%90%BD%E3%81%A8%E3%81%97/dp/B0FPXBP342/ref=sr_1_9?dib=eyJ2IjoiMSJ9.gDLB9qZA5Oe_OKZeWiCPYkDtJPsaM2dY9ggT8qBRmb1R9t6CtSImg_4fiCC8YDRn1x9RtmzCyXUtb7bTeAs7358OgUh0QDyn3Ei78v8z7nSDFOz6Xk5Nr0VajQypYa7hqvwr3x7ZKx10l1euIFIWwkHoUNT3f13R79vbrDxJ0KX-Kfm6-yhrL-cKB35fwkgHIEDlT3g91zpwloVKv5xji05oh-R6dAsNnYOSf5fxmVqeDOMbwPFQVw6cRifO6Ykgb8Vs-fhyc3QrBNk2J-9_S8WLKjfubMk5DEpCwfpRN8Q.hNv_9skUBo8ZoFMOSsA0eP1TcKFcw3jZhsjyoETeuVE&dib_tag=se&keywords=%E3%82%AF%E3%83%AC%E3%83%BC%E3%82%B8%E3%83%A5%2B%E3%82%AF%E3%83%AA%E3%82%A2%E3%82%AF%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%B3%E3%82%B0&qid=1798445048&sr=8-9&th=1",
                "link_text": "Amazonで商品をみる",
            },
            {
                "name": "無印良品 敏感肌用クレンジングオイル",
                "description": "お試しセット",
                "url":"https://www.amazon.co.jp/%E7%84%A1%E5%8D%B0%E8%89%AF%E5%93%81-%E6%95%8F%E6%84%9F%E8%82%8C%E7%94%A8%E3%81%8A%E8%A9%A6%E3%81%97%E3%82%BB%E3%83%83%E3%83%88-%E9%AB%98%E4%BF%9D%E6%B9%BF-20mL%C3%973-84935282/dp/B0H7R94GP1/ref=sr_1_2?dib=eyJ2IjoiMSJ9.qsX6NeKDTt4iROBHNX9tw_Ba4sUmkNQI8VN53X7VBwHv0_AwFTCAmNsvtFVidf2oQ5pQWbWPb0grIAJ2V14QEYhIX3TTuIyBEjZvsvMWbm9x-YUZ-l8c1BlCRPnfIOKnqXPQacJBIO5h3v9UYkikkd8BX6VqrekKgSeWre1rBOs1YfdCKQQIomC-eY51HDtGQ2626lWGs65DTkm5WIm7tnC8eGV8_T9LyZF_g4sqlADKN8A8DnNL_Fyda1pcj_OPnuJo9XvmL2jBY5fYKW9QX9UKn5_oVRFaEbZfbmCZN8E.IA-SES4oj6PazRkb_Eeumz80h9H_YTvMdrVGvchfDuw&dib_tag=se&keywords=%E3%83%88%E3%83%A9%E3%83%99%E3%83%AB%E3%82%BB%E3%83%83%E3%83%88+%E3%82%B9%E3%82%AD%E3%83%B3%E3%82%B1%E3%82%A2+%E7%84%A1%E5%8D%B0&qid=1798445293&sr=8-2",
                "link_text": "Amazonで商品をみる",
            },
            {
                "name": "FANCL マイルドクレンジングオイル",
                "description": "洗顔ミニ付きの初回限定セット",
                "url": "https://www.fancl.co.jp/1st_fancl/index.html",
                "link_text": "FANCL公式でお試し商品を見る",
            },
        ],

        "toner": [
            {
                "name": "トゥヴェール グリシルグリシン",
                "description": "お試しセット",
                "url":"https://www.tvert.jp/shop/products/tvt011-1s90hd0315",
                "link_text": "トゥヴェール公式HPをみる",
                },
            {
                "name": "キュレル 化粧水",
                "description": "お試しセット",
                "url": "https://www.amazon.co.jp/%E3%80%9020%E6%97%A5%E9%96%93%E3%83%88%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%AB%E3%82%BB%E3%83%83%E3%83%88%E3%80%91%E3%82%AD%E3%83%A5%E3%83%AC%E3%83%AB-%E3%83%95%E3%82%A7%E3%82%A4%E3%82%B9%E3%82%B1%E3%82%A2-%E3%81%97%E3%81%A3%E3%81%A8%E3%82%8A-%E5%8C%96%E7%B2%A7%E6%B0%B430ml-%E4%B9%B3%E6%B6%B230ml/dp/B01N5V1R1Y/ref=sr_1_5?dib=eyJ2IjoiMSJ9.Thmct-4RgRWnBgdTUEJFudYBw8nLpBZRBNhhgUmZICGdh1cM37qJUL86Xf7YYXOrMI2al3d5OcMScyU9Gw_db2pRZyjf37Q-99HbF9Dfga5gmDO7LoejJ6-9tnZaMhXv_wCFkCHjXhd7c0-7_JXpHLMzwAUKSJHFkOpMotqOLxzespqCjHGuEbjKxzUFUrEfjIPgEnIt-oQ2zyViPGPDeCsxZHtVCN--Sppp2YSd7i8u1xQSADEkWu9V9uOYAXz_0XhsPhwsqtPV_4KhTqwEjcKVih2VdAKYvxLKPXEdNE0.kuddmE39f18te6IOSqicLQPjpAzIZW3uqM9fVOr9LWU&dib_tag=se&keywords=%E3%82%AD%E3%83%A5%E3%83%AC%E3%83%AB+%E5%8C%96%E7%B2%A7%E6%B0%B4+%E3%81%8A%E8%A9%A6%E3%81%97&qid=1798445567&sr=8-5",
                "link_text": "Amazonで商品をみる",
            },
            {
                "name": "Anua アゼライン酸3CICA スキンクリアトナー",
                "description": "お試し商品の情報がありません",
                "url": "https://anuashop.jp/collections/lotion/products/3cica_azelaic_toner",
                "link_text": "Anua公式HPで商品をみる",
                },
        ],

        "serum": [
            {
                "name": "イニスフリー レチノールシカセラム",
                "description": "お試しセット",
                "url":"http://amazon.co.jp/%E3%80%90%E3%82%A4%E3%83%8B%E3%82%B9%E3%83%95%E3%83%AA%E3%83%BC%E3%80%91%E3%83%AC%E3%83%81%E3%83%8E%E3%83%BC%E3%83%AB-%E3%82%B7%E3%82%AB-%E3%83%AA%E3%83%9A%E3%82%A2-%E3%82%BB%E3%83%A9%E3%83%A0-%E3%82%BB%E3%83%83%E3%83%88%E3%80%90%E6%AD%A3%E8%A6%8F%E5%93%81%E3%80%91/dp/B0G1S8F6RN/ref=sr_1_1_sspa?dib=eyJ2IjoiMSJ9.D_otQnm_x7XNPTOksGYR1cvhR00Nk30-A81UbfqYYam81tDM5W2wNryG0ceZ0RimtkgBm62cOHLKgOjL-DsFGHnkxwIEeJGUZgaN6VXYm70iuej28VmWbzO7eN__P-bncf2b6RUgDYRX3x7rZ8910DGIC7RbbRTMLnWC_JhghMSiZgWKyNkrJCi55OMXiKh4eet1hkSfk3dcssmSR-qxWGyYwc7NaiuVjwLS6_2b9OhpPdXkIP9Ogv89hqjM3GnQWSVzwpwqSOkgUjphkFwL0SOEVD-oVl161xm4QZwyoz4.4QXxXQ_Vws9EN2tLfusF9LQyhConhbWfmYSHl8DcytI&dib_tag=se&keywords=%E3%82%A4%E3%83%8B%E3%82%B9%E3%83%95%E3%83%AA%E3%83%BC%2B%E3%81%8A%E8%A9%A6%E3%81%97%E3%82%BB%E3%83%83%E3%83%88&qid=1798445748&sr=8-1-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1",
                "link_text": "Amazonで商品をみる",
                },
            {
                "name": "KITEN 美容液",
                "description": "お試し商品の情報がありません",
                "url":"amazon.co.jp/アゼピュア-アゼライン酸-レチノール-ヒアルロン酸-オールインワン/dp/B0GSSRSP5V/ref=sr_1_1_sspa?dib=eyJ2IjoiMSJ9.3tX8axFUHPSxNcV6uwpJClHoODpLXLDUItTfD3Jiqv8RBmgWH7CaEP0ZQ9l62sDC-gDDTEVPr-dxwsOVdq6sHAVkmDI1PZ0he4Nu_DYBDI1L0R1rXmv5ObprW5keHIe_-FurrPHmL0kV45NwMB-5wIFj3gwOKCet5rWOm-BpcbtfBDIHZvMedHJcAD7giHmdjkQW1IHpmBOUgwU-R6EHPldPdHd51lSgl-T0OsqOh9s5a2MJBL6dhilNDrKJk0OZCwV5yv5zdaUlu5Rubi787erebjF5qZprwCbsC5k5wVw.IBp4V9z_y3cMm5dYm8fMPYc9caecUMFNDU2TDu7z1_Q&dib_tag=se&keywords=キテン+美容液&qid=1798445819&rdc=1&sr=8-1-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&psc=1",
                "link_text": "Amazonで商品をみる",
                },
            {
                "name": "Anua ビタミン10グルタチオンセラム",
                "description": "お試し商品の情報は未確認",
                "url":"https://anuashop.jp/products/vita_10?variant=42437984616553&country=JP&currency=JPY&utm_medium=product_sync&utm_source=google&utm_content=sag_organic&utm_campaign=sag_organic&srsltid=AY6E961ntfrv-DZskBjR8mbXObmYWZqEPsh88CxB2PLfgK4wbbSLVx8qsCc",
                "link_text": "Anua公式HPで商品をみる",
            },
        ],
    },

    # -------------------------
    # 混合肌・しっとり
    # -------------------------
    "combination_moist": {

        "cleansing": [
            {
                "name": "CLAYGE ポアスムージングクレンジングバーム",
                "description": "お試し商品の情報は未確認",
                "url":"https://www.amazon.co.jp/CLAYGE-%E3%82%AF%E3%83%AC%E3%83%BC%E3%82%B8%E3%83%A5-%E3%83%9D%E3%82%A2%E3%82%B9%E3%83%A0%E3%83%BC%E3%82%B8%E3%83%B3%E3%82%B0-%E3%82%AF%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%B3%E3%82%B0%E3%83%90%E3%83%BC%E3%83%A0-%E3%83%A1%E3%82%A4%E3%82%AF%E8%90%BD%E3%81%A8%E3%81%97/dp/B0FPXBP342/ref=sr_1_9?dib=eyJ2IjoiMSJ9.gDLB9qZA5Oe_OKZeWiCPYkDtJPsaM2dY9ggT8qBRmb1R9t6CtSImg_4fiCC8YDRn1x9RtmzCyXUtb7bTeAs7358OgUh0QDyn3Ei78v8z7nSDFOz6Xk5Nr0VajQypYa7hqvwr3x7ZKx10l1euIFIWwkHoUNT3f13R79vbrDxJ0KX-Kfm6-yhrL-cKB35fwkgHIEDlT3g91zpwloVKv5xji05oh-R6dAsNnYOSf5fxmVqeDOMbwPFQVw6cRifO6Ykgb8Vs-fhyc3QrBNk2J-9_S8WLKjfubMk5DEpCwfpRN8Q.hNv_9skUBo8ZoFMOSsA0eP1TcKFcw3jZhsjyoETeuVE&dib_tag=se&keywords=%E3%82%AF%E3%83%AC%E3%83%BC%E3%82%B8%E3%83%A5%2B%E3%82%AF%E3%83%AA%E3%82%A2%E3%82%AF%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%B3%E3%82%B0&qid=1798445048&sr=8-9&th=1",
                "link_text": "Amazonで商品をみる",
                },
            {
                "name": "無印良品 敏感肌用クレンジングオイル",
                "description": "お試し商品の情報は未確認",
                "url":"https://www.amazon.co.jp/MUJI-%E7%84%A1%E5%8D%B0%E8%89%AF%E5%93%81-%E6%95%8F%E6%84%9F%E8%82%8C%E7%94%A8%E3%82%AA%E3%82%A4%E3%83%AB%E3%82%AF%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%B3%E3%82%B0-%E3%83%BB300mL-84464843/dp/B0F1MCXQ3M/ref=sr_1_5?dib=eyJ2IjoiMSJ9.pnJ5bArM7pXhbaXDotuh5NfoaggyxgFc4LEIbRlAWPt1myul2z2LqZWfaKcNTaZc1Fy4CP8YtIy-i7AkJ4hy2oTgqdlR4_7t1OebkzbCgG8-wJujmDQHHeD9XQZ8xDIqWrEUqEg1KKe1-Af_DBNyIQ.y2cPC2azq--MNExPZzCgaBeTabigawnHO1htdGk8nPs&dib_tag=se&keywords=%E7%84%A1%E5%8D%B0%E8%89%AF%E5%93%81%2B%E3%82%AA%E3%82%A4%E3%83%AB%E3%82%AF%E3%83%AC%E3%83%B3%E3%82%B8%E3%83%B3%E3%82%B0%2B%E6%95%8F%E6%84%9F%E8%82%8C%E7%94%A8%2B400ml&qid=1798446052&sr=8-5&th=1",
                "link_text": "Amazonで商品をみる",
            },
            {
                "name": "FANCL マイルドクレンジングオイル",
                "description": "洗顔ミニ付きの初回限定セット",
                "url": "https://www.fancl.co.jp/1st_fancl/index.html",
                "link_text": "FANCL公式HPで商品を見る",
            },
        ],

        "toner": [
            {
                "name": "無印良品 敏感肌用お試しセット しっとり",
                "description": "化粧水・乳液などのミニボトルセット",
                "url": "https://www.muji.com/jp/ja/store/cmdty/detail/4550584935275",
                "link_text": "無印良品公式でお試し商品を見る",
            },
            {
                "name": "Anua ピーチ化粧水",
                "description": "お試し商品の情報は未確認",
                "price": "データがありません",
                "url": None,
                "link_text": None,
            },
        ],

        "serum": [
            {
                "name": "Anua PDRNセラム",
                "description": "お試し商品の情報は未確認",
                "price": "データがありません",
                "url": None,
                "link_text": None,
            },
            {
                 "name": "イニスフリー レチノールシカセラム",
                "description": "お試しセット",
                "url":"http://amazon.co.jp/%E3%80%90%E3%82%A4%E3%83%8B%E3%82%B9%E3%83%95%E3%83%AA%E3%83%BC%E3%80%91%E3%83%AC%E3%83%81%E3%83%8E%E3%83%BC%E3%83%AB-%E3%82%B7%E3%82%AB-%E3%83%AA%E3%83%9A%E3%82%A2-%E3%82%BB%E3%83%A9%E3%83%A0-%E3%82%BB%E3%83%83%E3%83%88%E3%80%90%E6%AD%A3%E8%A6%8F%E5%93%81%E3%80%91/dp/B0G1S8F6RN/ref=sr_1_1_sspa?dib=eyJ2IjoiMSJ9.D_otQnm_x7XNPTOksGYR1cvhR00Nk30-A81UbfqYYam81tDM5W2wNryG0ceZ0RimtkgBm62cOHLKgOjL-DsFGHnkxwIEeJGUZgaN6VXYm70iuej28VmWbzO7eN__P-bncf2b6RUgDYRX3x7rZ8910DGIC7RbbRTMLnWC_JhghMSiZgWKyNkrJCi55OMXiKh4eet1hkSfk3dcssmSR-qxWGyYwc7NaiuVjwLS6_2b9OhpPdXkIP9Ogv89hqjM3GnQWSVzwpwqSOkgUjphkFwL0SOEVD-oVl161xm4QZwyoz4.4QXxXQ_Vws9EN2tLfusF9LQyhConhbWfmYSHl8DcytI&dib_tag=se&keywords=%E3%82%A4%E3%83%8B%E3%82%B9%E3%83%95%E3%83%AA%E3%83%BC%2B%E3%81%8A%E8%A9%A6%E3%81%97%E3%82%BB%E3%83%83%E3%83%88&qid=1798445748&sr=8-1-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1",
                "link_text": "Amazonで商品をみる",
                },
            {
                "name": "メラノCC プレミアム美容液",
                "description": "お試し商品の情報は未確認",
                "url":"https://www.amazon.co.jp/%E3%83%A1%E3%83%A9%E3%83%8ECC-%E8%96%AC%E7%94%A8%E3%81%97%E3%81%BF%E9%9B%86%E4%B8%AD%E5%AF%BE%E7%AD%96%E3%83%97%E3%83%AC%E3%83%9F%E3%82%A2%E3%83%A0%E7%BE%8E%E5%AE%B9%E6%B6%B2-20%E3%83%9F%E3%83%AA%E3%83%AA%E3%83%83%E3%83%88%E3%83%AB-x-1/dp/B08WMJB5WV/ref=sr_1_5?dib=eyJ2IjoiMSJ9.Z_5mrUts_yHYQJ_bZwgInPw1IsggT6bi-wnuuefG8L8lC1cQ3UlkXIutC_RTmNZTtYDpHkmyLD7mLCcilpmzc_YJDMxM5aVE0QZoo76Dkvq9TFzPGordTdSthN1uEvoF11iFX11D9lfNIyNRhTN_4F8etRxNyPw5b0nA3u3Rr0IdEl1ZaprsdoKVcHO0R5M42RCEpHg4YQYkY64xpzQvrhf1_1sZxLFSu7B373UDUtNjn62o5rQ3LAgzsBmJ3u8K37OXUZTJBf_gv2oPpltWmxRTHdZg2Dl-0JDPbO13aDs.1oEbHBe49Rg1iIZKa93icZjPGsq3IYMUt-2OxbzLh4g&dib_tag=se&keywords=%E3%83%A1%E3%83%A9%E3%83%8Ecc+%E7%BE%8E%E5%AE%B9%E6%B6%B2&qid=1798446213&sr=8-5",
                "link_text": "Amazonで商品をみる",
                },
        ],
    },

    # -------------------------
    # 脂性肌
    # -------------------------
    "oily": {

        "cleansing": [
            {
                "name": "FANCL マイルドクレンジングオイル",
                "description": "洗顔ミニ付きの初回限定セット",
                "url": "https://www.fancl.co.jp/1st_fancl/index.html",
                "link_text": "FANCL公式でお試し商品を見る",
            },
        ],

        "toner": [
            {
                 "name": "肌ラボ　白潤プレミアム",
                "description": "お試し商品の情報は未確認",
                "url": "https://www.amazon.co.jp/%E3%80%90%E5%8C%BB%E8%96%AC%E9%83%A8%E5%A4%96%E5%93%81%E3%80%91%E8%82%8C%E3%83%A9%E3%83%9C-%E7%99%BD%E6%BD%A4%E3%83%97%E3%83%AC%E3%83%9F%E3%82%A2%E3%83%A0-%E8%96%AC%E7%94%A8%E6%B5%B8%E9%80%8F%E7%BE%8E%E7%99%BD%E5%8C%96%E7%B2%A7%E6%B0%B4-170mL-%E6%A5%B5%E6%BD%A4%E3%82%B5%E3%82%B7%E3%82%A7%E3%83%83%E3%83%88%E4%BB%98/dp/B0C6584NWH/ref=sr_1_3?__mk_ja_JP=%E3%82%AB%E3%82%BF%E3%82%AB%E3%83%8A&crid=3VV1WT0ZZFPNH&dib=eyJ2IjoiMSJ9.zdR2ljiGPnOMGyb0W2a-OChAThrn45NndwatnXuSmy2qgbEqnV4nxqZ87y4FBqHbnA4sJYXYAomXbFbXdIiaKvNNvpfKexuJf45jBGwihiVwDmOOeFszpHqkmKFaSM2FWXGIdB2CKJkTUk-Ubckqfo794d16IAsWcb-D9o17C5-_JnJmEx1CR6s73xPhmWE0P_4DZDWDBJlyUY0Lvwv-mgvPWDoY_6SZ7IsbfOYZXkaJJ6t0UMdxdew8dYowXjGWZJybMKidgfmJrDkRJ4BpC5aJyHcsMQzasfRhxui72Kg.72XCSAwOWnHhy03uTGh9m7fLa1DNZeaCnQRTaI69yQI&dib_tag=se&keywords=%E7%99%BD%E6%BD%A4%2B%E3%81%8A%E8%A9%A6%E3%81%97&qid=1798444572&sprefix=%E7%99%BD%E6%BD%A4%2B%E3%81%8A%E8%A9%A6%E3%81%97%2Caps%2C333&sr=8-3&th=1",
                "link_text": "Amazonで商品をみる",
            },
            {
                "name": "無印良品 敏感肌用お試しセット しっとり",
                "description": "化粧水・乳液などのミニボトルセット",
                "url": "https://www.muji.com/jp/ja/store/cmdty/detail/4550584935275",
                "link_text": "無印良品公式HPで商品をみる",
            },
        ],

        "serum": [
            {
                "name": "Anua アゼライン酸15美容液",
                "description": "お試し商品の情報は未確認",
                "url": "https://anuashop.jp/products/side0010?srsltid=AY6E96078VK0F9PCKCAiNIrJ7k7jqacKwMQoRB8g4hw82VniqbIICtsT",
                "link_text": "Anua公式HPで商品をみる",
                },
        ],
    },
}

# -----------------------------------------------------
# 診断結果と商品グループを対応させる
# -----------------------------------------------------

result_to_skin_type = {
    "高保湿": "dry",
    "高保湿ニキビ予防": "dry",
    "ニキビ予防": "combination_fresh",
    "さっぱり系": "combination_fresh",
    "刺激に弱いニキビ予防": "combination_moist",
    "強力なニキビ予防": "oily",
}
