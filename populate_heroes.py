import os
import urllib.request
import sqlite3

HEROES_DATA = [
    # --- First generation heroes (1947–1962) ---
    {
        "id": 1,
        "name": "Major Somnath Sharma",
        "rank_title": "Major",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Battle of Badgam (1947 Kashmir Operations)",
        "service_branch": "Indian Army",
        "regiment": "4 Kumaon",
        "year": 1947,
        "date_of_action": "3 November 1947",
        "summary": "First recipient of India's highest wartime gallantry decoration. Defended Srinagar airfield against a much larger enemy force of 500+ raiders, fighting to the last man and last round.",
        "citation": "On 3 November 1947, Major Somnath Sharma's company was ordered on a fighting patrol to Badgam in the Kashmir Valley. His position came under heavy mortar bombardment and simultaneous assault by an enemy force of over 500 raiders. Outnumbered seven to one, Major Sharma gallantly rushed across the open ground under devastating fire to coordinate his platoon positions and personally loaded magazines for his machine gunners. His wireless message before martyrdom was: 'The enemies are only 50 yards from us. We are heavily outnumbered. We are under devastating fire. I shall not withdraw an inch but will fight to our last man and our last round.' His heroic sacrifice delayed the enemy advance and saved the Srinagar airfield.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/qupMJUpb3ih9yZFtDS2s1VdAygvLpNT_FipWYMq1aRFz-y72c_vsikiFJKjbVR1yURiWtCW1tmZM8zYOq_PdfImHqaACg5kB2PJtvTmSozylsFOzYhdWPBpVaSpDxGexo2HwysXZ5FV1kX6RfUSIJ27vkQ2SJPFxGUiemM8QX3Q?purpose=inline",
        "image_file": "1_somnath_sharma.jpg",
        "quote": "I shall not withdraw an inch but will fight to our last man and our last round."
    },
    {
        "id": 2,
        "name": "Naik Jadunath Singh",
        "rank_title": "Naik",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Defense of Naushera (1948 Operations)",
        "service_branch": "Indian Army",
        "regiment": "1 Rajput",
        "year": 1948,
        "date_of_action": "6 February 1948",
        "summary": "Fought bravely while defending his forward picket at Tain Dhar, Naushera. When all his men were wounded or martyred, he single-handedly charged the enemy with a sten gun to save his post.",
        "citation": "At Tain Dhar on 6 February 1948, Naik Jadunath Singh was in command of a forward section post. Over 3,000 enemy raiders attacked his post in overwhelming waves under mortar and machine gun fire. During the third ferocious wave, when all post defenders were either killed or seriously wounded, Naik Jadunath Singh, though already wounded in the head and arms, took a Sten gun and charged single-handedly into the attacking enemy ranks, firing with devastating precision and routing the attackers before succumbing to a bullet in the head.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/yqhd324DwahmG7m0ygkkiAHUH1XwSlWBRVl3ki7oU4WeeNVQVJdcsDLLimUrfXEpg40Z_azutAJ9_ZjYpEOFbD_EL-WO00NFpouOOE5xbW3xcOwCET1tY9tPAEmZoxYFfEOyszSop1le-e_A9X2kjED_foVzAKL6TM3Mlz0eYk4?purpose=inline",
        "image_file": "2_jadunath_singh.jpg",
        "quote": "A true soldier does not abandon his post as long as breath remains in his chest."
    },
    {
        "id": 3,
        "name": "Second Lieutenant Rama Raghoba Rane",
        "rank_title": "Second Lieutenant",
        "award": "Param Vir Chakra",
        "battle": "Advance from Naushera to Rajouri",
        "service_branch": "Indian Army",
        "regiment": "Bombay Sappers (Corps of Engineers)",
        "year": 1948,
        "date_of_action": "8 April 1948",
        "summary": "Cleared obstacles and mines under continuous artillery shelling to facilitate the vital advance of Indian tanks and infantry to relieve Rajouri.",
        "citation": "On 8 April 1948, during the advance to relieve Rajouri, Second Lieutenant Rama Raghoba Rane of the Bombay Sappers was tasked with clearing mines and roadblock obstacles under murderous enemy artillery and mortar fire. Although wounded by mortar shrapnel, he crawled ahead, blasted roadblocks, and cleared anti-tank mines under intense enemy fire for 72 continuous hours, enabling Indian tanks to advance rapidly and save thousands of innocent lives in Rajouri.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/7ZpDpHZuk0f72XnCE0M7A-H4qbkPnHCJxCBhfzstdgfC6LfahP6CQg53kuEgS1bPuqF3uv-6g30-v8KX7rIolEsOnJM0AvBwhx0l1mAYqh3TDwDWbLBPLFcm3zvJkBqILdzs46LjYgqo8TkiddPrOuxAcGcFy7swt7w9MdGMXHg?purpose=inline",
        "image_file": "3_rama_raghoba_rane.jpg",
        "quote": "When the army advances, the sappers pave the path through fire and steel."
    },
    {
        "id": 4,
        "name": "Company Havildar Major Piru Singh",
        "rank_title": "Company Havildar Major",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Battle of Darapari (Tithwal Sector)",
        "service_branch": "Indian Army",
        "regiment": "6 Rajputana Rifles",
        "year": 1948,
        "date_of_action": "18 July 1948",
        "summary": "Continued attacking heavily fortified enemy medium machine gun bunkers single-handedly despite catastrophic wounds until silencing the enemy stronghold.",
        "citation": "On 18 July 1948, Company Havildar Major Piru Singh was commanding a section during an assault on a formidable ridge at Darapari in the Tithwal sector. Half of his company was decimated by devastating enemy machine gun fire. Unflinching, Piru Singh single-handedly assaulted the first enemy trench, bayoneted the gunners, and though bleeding profusely from shrapnel and bullet wounds, charged the second and third enemy bunkers with hand grenades, silencing the enemy posts before falling as a martyr.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/XuO6uUP8VX9aRu4I9xdW_wineBdcAvghXQHxykIacoNB-d-3zraPuzjbHC5usQIpiGtfzpvqFQPKOTxfT5CN_FlbKP71qJ4ds4PwsX7uHXhDJ-x7gYhp1sBAFKimSwIjuRAfVx-cKCxEz2dxGNNE7s9GrW7OT262gaTYgMqX58s?purpose=inline",
        "image_file": "4_piru_singh.jpg",
        "quote": "Forward! Rajputana Rifles never takes a step back!"
    },
    {
        "id": 5,
        "name": "Lance Naik Karam Singh",
        "rank_title": "Lance Naik",
        "award": "Param Vir Chakra",
        "battle": "Battle of Richhmar Gali (Tithwal)",
        "service_branch": "Indian Army",
        "regiment": "1 Sikh",
        "year": 1948,
        "date_of_action": "13 October 1948",
        "summary": "Defended his forward outpost against eight fierce, successive enemy attacks despite multiple shrapnel wounds, refusing to yield an inch of ground.",
        "citation": "On 13 October 1948, the enemy launched eight successive brigade-strength attacks supported by heavy artillery on the forward post at Richhmar Gali held by Lance Naik Karam Singh. Outnumbered and repeatedly wounded, he moved from trench to trench under intense shelling, supplying ammunition and personally bayoneting enemy attackers who breached his trenches, completely breaking the enemy's offensive spirit.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/wd1bw1wShoWQPz00pANrjKOSbVp8aoGlybNNXVW7rvwK7ihunOjyoRIPAR1IJB-6BCZuf9GR6ZAGzO2K2tTlcpLjrLY3W_4pYpsQ5pscL4BHlLQM_PxKomKdyBAnyiXrL8P_YphD0dQlN007RzCEh3tsr8KaFkfalZW3QSoIt2g?purpose=inline",
        "image_file": "5_karam_singh.jpg",
        "quote": "Bole So Nihal, Sat Sri Akal! The post will stand as long as a Sikh lives."
    },
    {
        "id": 6,
        "name": "Captain Gurbachan Singh Salaria",
        "rank_title": "Captain",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Operation in Katanga (UN Peacekeeping, Congo)",
        "service_branch": "Indian Army",
        "regiment": "3/1 Gorkha Rifles",
        "year": 1961,
        "date_of_action": "5 December 1961",
        "summary": "Led a daring bayonet and kukri charge against 150 heavily armed Katangese gendarmes and two armoured cars to clear a vital United Nations roadblock in Congo.",
        "citation": "On 5 December 1961, Captain Gurbachan Singh Salaria led a small detachment of Gorkha soldiers to clear an illegal roadblock set up by 150 Katangese rebels supported by armoured cars in Elisabethville, Congo. Knowing that inaction would compromise the entire UN Headquarters, Captain Salaria launched a ferocious bayonet and kukri charge, killing 40 enemy fighters. Though hit in the neck by enemy burst fire, he continued fighting till he collapsed, demonstrating unmatched valour on foreign soil.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/PX-BOM93m9OzPjlWXm2xv9aN1ILk4jdXsCxHTwZb32ZhO9Om4WQrOQyZYCaQQdeD-VJijqxIQECsv1tcD-IQgune_0HOpTsb7wcQ_qyiflLgfSFZJy-2ExpsCDJgzYfRlLSt_BLPSh2vwtojUXsvjjaYI5Y0VX4US4xOTb4s_BQ?purpose=inline",
        "image_file": "6_gurbachan_singh_salaria.jpg",
        "quote": "Jai Mahakali, Ayo Gorkhali! For the honour of the Indian Tricolour!"
    },
    {
        "id": 7,
        "name": "Major Dhan Singh Thapa",
        "rank_title": "Major",
        "award": "Param Vir Chakra",
        "battle": "Battle of Sirijap (1962 Sino-Indian War)",
        "service_branch": "Indian Army",
        "regiment": "1/8 Gorkha Rifles",
        "year": 1962,
        "date_of_action": "20 October 1962",
        "summary": "Repelled repeated Chinese infantry and tank assaults at Sirijap-1 post on the north bank of Pangong Lake, engaging in hand-to-hand combat.",
        "citation": "On 20 October 1962, Major Dhan Singh Thapa was commanding Sirijap-1 forward post at Pangong Lake, Ladakh. The Chinese attacked the post in waves supported by heavy artillery, mortars, and tanks. Under Major Thapa's fierce leadership, his platoon repulsed two overwhelming assaults. When the third wave overran the position, Major Thapa jumped out of his trench and killed numerous enemy soldiers in ferocious hand-to-hand combat with his kukri before being overpowered.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/Q4GcyiAaPKC5exzWuHPRNAswp4QkGrE_M2vZ4KDrT932K7hbBKyunhONJsvdH2XtNf_lWPzMc-4FElTH80TF_FUZXg2s8dfNzNV2AiwG8qyUTw9512eCqjR0ggHIXBEnos0cOidxWyv911nLAgw7lHu-b2EiGDihdI13ILUTrxw?purpose=inline",
        "image_file": "7_dhan_singh_thapa.jpg",
        "quote": "Better to die with honour than live as a coward."
    },
    {
        "id": 8,
        "name": "Subedar Joginder Singh",
        "rank_title": "Subedar",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Battle of Bum La / Tongpen La (1962 Sino-Indian War)",
        "service_branch": "Indian Army",
        "regiment": "1 Sikh",
        "year": 1962,
        "date_of_action": "23 October 1962",
        "summary": "Led his platoon against three waves of hundreds of Chinese attackers at Bum La, fixing bayonets in a final heroic stand against insurmountable odds.",
        "citation": "On 23 October 1962, Subedar Joginder Singh was commanding a platoon at the Tongpen La ridge near Bum La in NEFA (Arunachal Pradesh). Chinese troops attacked his post in three waves of 200 soldiers each. Subedar Joginder Singh moved from trench to trench directing fire. Even after losing half his men and sustaining severe thigh wounds, he personally manned a light machine gun. When ammunition ran out, he fixed bayonet and led his surviving men in a ferocious bayonet charge, shouting the Sikh battle cry.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/0UTAfRXXmfx4_wVuZ_80pJ11nmG2wdpYlql60FXN8VJq1Q6X5FBzYglGnFmQGxOBOJcXfM-FjibwHaeD0rLeCA4L0n8tlEbqozVkwl094WerCZWjQKID3dTxVvUtNTDr_oGXmoTOS9_hLd9tAQc9tMOOnFr1Y1mXUeq0K_hzVqY?purpose=inline",
        "image_file": "8_joginder_singh.jpg",
        "quote": "Bole So Nihal, Sat Sri Akal! We fight until our bayonets shatter!"
    },
    {
        "id": 9,
        "name": "Major Shaitan Singh",
        "rank_title": "Major",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Battle of Rezang La, Chushul (1962 Sino-Indian War)",
        "service_branch": "Indian Army",
        "regiment": "13 Kumaon",
        "year": 1962,
        "date_of_action": "18 November 1962",
        "summary": "The immortal stand of Charlie Company at 16,000 ft in Chushul, Ladakh, where 120 Indian soldiers fought to the last man, inflicting over 1,000 casualties on the invading Chinese army.",
        "citation": "On 18 November 1962 at Rezang La, Ladakh, Major Shaitan Singh commanded Charlie Company, 13 Kumaon. Surrounded by wave after wave of Chinese troops backed by artillery, Major Shaitan Singh moved fearlessly from trench to trench under intense fire to motivate his men. Mortally wounded by machine gun burst fire, he refused to be evacuated and ordered his weapon to be tied to his body so he could keep firing until his last breath.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/LnHwHqNYU9uEOvuoFOdnNGTXBaZOUdGfkKQXbj-cUovEin9GndD8_ymWuLIAk_EKg9x2FsYqvYI3pMQZvsImjEWvSezrx0vWHcylGAINQraw3qyqzEsGTEW2b9KxZ8S78h2hRDb6fxzIBv30CRRZh1VsbK4wpcXex2z7AXukERk?purpose=inline",
        "image_file": "9_shaitan_singh.jpg",
        "quote": "How can a man die better than facing fearful odds, for the ashes of his fathers, and the temples of his gods?"
    },

    # --- 1965 and 1971 war heroes ---
    {
        "id": 10,
        "name": "Lieutenant Colonel Ardeshir Burzorji Tarapore",
        "rank_title": "Lieutenant Colonel",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Battle of Chawinda & Phillora (1965 Indo-Pak War)",
        "service_branch": "Indian Army",
        "regiment": "Poona Horse (17 Horse)",
        "year": 1965,
        "date_of_action": "11 September 1965",
        "summary": "Led his armoured tank regiment from the front during the greatest tank battle since WWII, destroying over 60 enemy Pakistani tanks despite sustaining severe burns.",
        "citation": "From 11 to 16 September 1965 at Phillora and Chawinda in the Sialkot sector, Lt Col A.B. Tarapore commanded the Poona Horse. Defying continuous heavy shelling, he led his regiment deep into enemy territory. Though severely injured early in the battle, he refused to leave his Centurion tank, directing precise strikes that destroyed 60 Pakistani Patton tanks. On 16 September, while coordinating the capture of Jassoran, a high-explosive shell mortally wounded him inside his tank.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/4Slh2CBfVSCnMl1pbXEcFiAM80pLFfV7ucO9uUpeLBkmqdg48dShEjhBltrWMH0CPy6pLgooV_TXur6Mtzzm6XYhFekxHMrqrfwNheEdg7g5f9bwGOnbs5HyCsd7qMk-0WtndZPppsm3fW0OpijW7R1GjijOYJzD_OEDqxXBXuE?purpose=inline",
        "image_file": "10_ardeshir_tarapore.jpg",
        "quote": "The regiment will move forward, tank by tank, until the enemy is crushed."
    },
    {
        "id": 11,
        "name": "CQMH Abdul Hamid",
        "rank_title": "Company Quartermaster Havildar",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Battle of Asal Uttar, Khemkaran (1965 Indo-Pak War)",
        "service_branch": "Indian Army",
        "regiment": "4 Grenadiers",
        "year": 1965,
        "date_of_action": "10 September 1965",
        "summary": "Single-handedly destroyed eight Pakistani Patton tanks using a jeep-mounted recoilless gun, turning the battlefield into the famous 'Patton Nagar'.",
        "citation": "On 9–10 September 1965, in the sugarcane fields of Asal Uttar, CQMH Abdul Hamid positioned his jeep-mounted recoilless gun directly in the path of Pakistan's 1st Armoured Division. He knocked out enemy Patton tanks one by one at point-blank range under heavy machine gun and tank shell fire. While aiming at his eighth enemy tank, an explosive shell hit his jeep, resulting in his supreme martyrdom after turning the tide of the 1965 war.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/HrbiyvAE-Uzh1TFJHbUghUHl4qB5_YyG27ITeZxxjvnzjzPVSsg3NN-ihe8uedMz8GIyxKdTE6r83jiTHzVG0Lx11VdwtYFm8iuM6Gi5ws0lX6Q7RKlO0gKiekgP_i8A3_7PDhVGVwvwseMSLUGy7zAPFje5omq7RKhNcYrlAGs?purpose=inline",
        "image_file": "11_abdul_hamid.jpg",
        "quote": "One gun, one jeep, and the unflinching courage of Bharat Mata's son."
    },
    {
        "id": 12,
        "name": "Lance Naik Albert Ekka",
        "rank_title": "Lance Naik",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Battle of Gangasagar (1971 Indo-Pak War)",
        "service_branch": "Indian Army",
        "regiment": "14 Guards",
        "year": 1971,
        "date_of_action": "4 December 1971",
        "summary": "Silenced fortified enemy medium machine gun bunkers single-handedly during the advance toward Agartala, securing victory at the cost of his life.",
        "citation": "During the assault on fortified enemy positions at Gangasagar on the Eastern front on 3–4 December 1971, Lance Naik Albert Ekka noticed an enemy medium machine gun raining lethal fire on his company. With complete disregard for his safety, he charged the bunker, bayoneted two enemy soldiers, and silenced the gun. When another machine gun on top of a building opened fire, he crawled through fire despite being gravely wounded and lobbed a grenade through the loophole, killing the crew before breathing his last.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/yaxJ3d3K5-wla_FTaNEUdLuEaRbkRafJu51qvOf53B-oEvxOCRoD3ehn57GWpZ1bRFhmtBUabvqAhfFvtzlo7o4ETQyBiU-sGEYwmSDHcdL8p-LZRuD9_2SzZllnUiIAKnvF0SiqVWi39pySwOVd37eNVj_T24GSpCj9uPhaJlw?purpose=inline",
        "image_file": "12_albert_ekka.jpg",
        "quote": "Bunkers can be rebuilt, but the honour of India stands forever."
    },
    {
        "id": 13,
        "name": "Flying Officer Nirmal Jit Singh Sekhon",
        "rank_title": "Flying Officer",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Air Defense of Srinagar Airfield (1971 Indo-Pak War)",
        "service_branch": "Indian Air Force",
        "regiment": "No. 18 Squadron 'Flying Bullets'",
        "year": 1971,
        "date_of_action": "14 December 1971",
        "summary": "Sole Indian Air Force recipient of the Param Vir Chakra, who took off in his Gnat fighter amid bombing and engaged six enemy PAF Sabre jets solo.",
        "citation": "On 14 December 1971, Srinagar airfield was attacked by six Pakistani F-86 Sabre jets. Flying Officer Nirmal Jit Singh Sekhon scrambled his diminutive Gnat fighter under direct bomb hits on the runway. In the ensuing dogfight at tree-top height, he shot down one Sabre and severely damaged another. Outnumbered 6 to 1, his aircraft was eventually hit and crashed near Badgam, securing eternal glory as the Indian Air Force's only Param Vir Chakra recipient.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/xpBln1_Sso-Xwk_HHfZIEQeExP1MAz2rkVGqizPMf9wnQ5MrkPmHT8YiHCk3DWdzLV47j585RXGHUlbtVFyVgJB5OXCaHXO4grX8k6J-f7vemVEttbd4zy7lWx--L5nKjNcbbDONiBpru4PU8F0-bIaH63fijnpxJyLMJ-dy7NA?purpose=inline",
        "image_file": "13_nirmal_jit_sekhon.jpg",
        "quote": "Nabhaḥ-Spṛśaṁ Dīptam! Touch the sky with glory, fear no enemy."
    },
    {
        "id": 14,
        "name": "Major Hoshiar Singh",
        "rank_title": "Major (later Brigadier)",
        "award": "Param Vir Chakra",
        "battle": "Battle of Basantar, Shakargarh (1971 Indo-Pak War)",
        "service_branch": "Indian Army",
        "regiment": "3 Grenadiers",
        "year": 1971,
        "date_of_action": "15–17 December 1971",
        "summary": "Spearheaded the bridgehead across the Basantar River at Jarpal, moving among machine-gun nests and repelling three massive enemy counterattacks despite heavy shrapnel wounds.",
        "citation": "On 15 December 1971, Major Hoshiar Singh was ordered to establish a bridgehead across the Basantar River at Jarpal. His company came under intense crossfire from machine guns and heavy artillery. On 17 December, the enemy launched three counterattacks supported by armour. Though severely wounded, Major Hoshiar Singh refused evacuation, ran from trench to trench cheering his men, and personally manned a machine gun, breaking the back of the enemy's armored offensive.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/myEWKmJOC2EiKjeaVnQ7fBtbcMsRWez4pIWdoT4olb3Fnb0ekE_6KzOvsiMdF7FYuB-wlAJ0iZIuBn_HqGYrC5NC45nTmkZRwTu7ix0hRY2N6CGjF6M6bcrHoh8eCs89GMpEaV4l-6uHMsA-rid9w6jbIP7LQNG9rJHoXfZU-1c?purpose=inline",
        "image_file": "14_hoshiar_singh.jpg",
        "quote": "Courage is not the absence of fear, but the mastery of duty in front of it."
    },
    {
        "id": 15,
        "name": "Second Lieutenant Arun Khetarpal",
        "rank_title": "Second Lieutenant",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Battle of Basantar (1971 Indo-Pak War)",
        "service_branch": "Indian Army",
        "regiment": "17 Horse (Poona Horse)",
        "year": 1971,
        "date_of_action": "16 December 1971",
        "summary": "India's youngest Param Vir Chakra recipient (aged 21). Destroyed ten enemy Patton tanks in his Centurion tank 'Famagusta', refusing to abandon his burning tank.",
        "citation": "On 16 December 1971 at the Battle of Basantar, 2nd Lt Arun Khetarpal's squadron was encircled by a superior force of Pakistani Patton tanks. In an epic tank battle, Khetarpal destroyed ten enemy tanks. When his tank caught fire and he was ordered to abandon it, he famously replied over the radio: 'No, Sir, I will not abandon my tank. My gun is still working and I will get these bastards.' He destroyed the final enemy tank at 100 meters before a mortal hit ended his life.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/DYcTljkG1H0xfOXwwDKk1TFhFr5G4p3iQ32pK57VP1ktpTEyqwYaEKzF9DVk2CPLeyN7azW-YzbU-YtWwqz9o7gEcwm-RcJ0Be92PJqGKOKEDU9KJqyTeuV1djtPlQ-p_K5w-rNt1kGbGMIZ-SHdHPN_ms6X3Ie_nLSFAob21TQ?purpose=inline",
        "image_file": "15_arun_khetarpal.jpg",
        "quote": "No, Sir, I will not abandon my tank. My main gun is still working and I will get these bastards."
    },

    # --- 1987 and Kargil War heroes (1999) ---
    {
        "id": 16,
        "name": "Subedar Major (Hony. Capt.) Bana Singh",
        "rank_title": "Naib Subedar (later Hony. Capt.)",
        "award": "Param Vir Chakra",
        "battle": "Operation Rajiv, Siachen Glacier (1987)",
        "service_branch": "Indian Army",
        "regiment": "8 Jammu and Kashmir Light Infantry (8 JAK LI)",
        "year": 1987,
        "date_of_action": "26 June 1987",
        "summary": "Led the daredevil assault team that conquered an enemy stronghold atop a 1,500-foot sheer ice wall at 21,153 ft in -40°C blizzard, now named Bana Post.",
        "citation": "In June 1987, enemy forces occupied an impregnable observation post at 21,153 feet on the Saltoro ridge overlooking the entire Siachen glacier. Naib Subedar Bana Singh volunteered to lead a team of five men to scale the nearly vertical 1,500 ft sheer ice wall in blinding blizzard and sub-zero temperatures. Crawling into the enemy perimeter, he lobbed grenades into the bunker and cleared the post in fierce hand-to-hand combat, establishing permanent Indian control.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/E1EZOqiR1OyiUjk0xKLDBebu97-yXaWLWIxCZ0UtjtICv42sDOqpVvG619k_tOwz8zQbj81DxXu1wVWQ8Rt8ApP9OVP7OOv8asrX0WfDYhf7c2s2guFKjEo5-UO3C0mtN-eUavhAAImEpoj14LFeSZkq6rdzKoD_t3M8rrSBUt0?purpose=inline",
        "image_file": "16_bana_singh.jpg",
        "quote": "In Siachen, the cold tests your flesh, but courage warms your blood for Bharat Mata."
    },
    {
        "id": 17,
        "name": "Major Ramaswamy Parameswaran",
        "rank_title": "Major",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Operation Pawan, Sri Lanka (IPKF 1987)",
        "service_branch": "Indian Army",
        "regiment": "8 Mahar",
        "year": 1987,
        "date_of_action": "25 November 1987",
        "summary": "Turned a deadly night ambush into a decisive victory; though shot through the chest, snatched the rifle from the militant commander and led his men to victory.",
        "citation": "On 25 November 1987, Major Ramaswamy Parameswaran was leading his column on a search operation in Jaffna, Sri Lanka, when his unit was ambushed by heavily armed LTTE militants with machine guns. Major Parameswaran coolly surprised the militants by counter-attacking from the rear. Shot in the chest, he grappled with the militant commander, snatched his rifle, and killed him. Continuing to shout orders to his men while bleeding profusely, he inspired his troops to completely rout the ambush.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/rinQC6knKPM6cgany16PxDFbMFUzBjvaspk_Hr5JZgX0nN5rTe0ZvDFv1CjYWxZbsblyOAaiP3U6ZNeO78ztEqkzY4tCPTKbzAr0HDlNDfGjLkJYZmYkWQ96S32N9ZWoC9C8bMdisk2_MgR5bmYKzpU1cwQuRCNvBq0wSP6Dyt4?purpose=inline",
        "image_file": "17_ramaswamy_parameswaran.jpg",
        "quote": "Attack is the best defense; when trapped in an ambush, charge through the fire!"
    },
    {
        "id": 18,
        "name": "Captain Vikram Batra",
        "rank_title": "Captain",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Capture of Point 5140 & Point 4875 (Kargil War 1999)",
        "service_branch": "Indian Army",
        "regiment": "13 Jammu and Kashmir Rifles (13 JAK RIF)",
        "year": 1999,
        "date_of_action": "7 July 1999",
        "summary": "Immortalized as 'Shershah', led audacious direct cliff assaults to capture Point 5140 and Point 4875 under murderous artillery fire with the battle cry 'Yeh Dil Mange More!'.",
        "citation": "During Operation Vijay in June–July 1999, Captain Vikram Batra led his company in capturing Point 5140 in a daredevil night assault. On 7 July 1999, during the fierce assault on Point 4875, he led from the front, killing five enemy soldiers in hand-to-hand combat. When a junior comrade was wounded, Captain Batra exposed himself to intense fire to drag him to safety, where he was mortally wounded by enemy sniper fire, securing victory for India.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/8-0F3UPYZQpS9T3wRx9nfMP8VCGfx4_4D4YGeF1pZkIYk_5wVGFBa_5zyiLyDOt0y45bcAPhb6Edx68nIhZCUlDUo2enE4fXZbJAk6pwsnYS8ZJIq1JHjfXidIyGZg5Onu52a9cOVH8blXAuPGV_Q7O2NUzoqJ1yQeYPIuBzTLY?purpose=inline",
        "image_file": "18_vikram_batra.jpg",
        "quote": "Yeh Dil Mange More! Either I will come back after hoisting the Tricolour, or I will come back wrapped in it."
    },
    {
        "id": 19,
        "name": "Captain Manoj Kumar Pandey",
        "rank_title": "Captain",
        "award": "Param Vir Chakra (Posthumous)",
        "battle": "Capture of Jubar Top & Khalubar Ridge (Kargil War 1999)",
        "service_branch": "Indian Army",
        "regiment": "1/11 Gorkha Rifles",
        "year": 1999,
        "date_of_action": "3 July 1999",
        "summary": "Led fearless night assaults across knife-edge ridges to clear Khalubar, charging through devastating fire to neutralize four enemy bunkers single-handedly.",
        "citation": "On the night of 2–3 July 1999, Captain Manoj Kumar Pandey was tasked with clearing Khalubar Ridge in the Batalik sector. Defying murderous crossfire, he charged ahead, killed two enemy soldiers in the first bunker, and destroyed the second. Despite sustaining bleeding shoulder and leg wounds, he charged the fourth bunker and silenced it with a grenade, shouting his Gorkha war cry as he fell mortally wounded, paving the way for the victory of his battalion.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/V7rJ3v4VbjUn7P_QroRfljYFLfEdrpMSknNkSIJq5uscK41CDR5GWrh_-0s_EKRj0-xvAY6IoPEhUxgRBQv9OqoNyetfxHyBnbnud2HMS6i4ySpFYPALbN_Y6lPorWOe5UdCAZUNMtp_1Yefrel1H13WFcZ3NtyWtW2whr-lgvI?purpose=inline",
        "image_file": "19_manoj_kumar_pandey.jpg",
        "quote": "If death strikes before I prove my blood, I promise, I will kill Death!"
    },
    {
        "id": 20,
        "name": "Subedar Major (Hony. Capt.) Yogendra Singh Yadav",
        "rank_title": "Grenadier (later Hony. Capt.)",
        "award": "Param Vir Chakra",
        "battle": "Battle of Tiger Hill (Kargil War 1999)",
        "service_branch": "Indian Army",
        "regiment": "18 Grenadiers",
        "year": 1999,
        "date_of_action": "3–4 July 1999",
        "summary": "Scaled the vertical, ice-bound cliff of Tiger Hill with 15 bullet wounds, neutralized two fortified enemy machine gun bunkers, and secured the summit.",
        "citation": "On 3–4 July 1999, 19-year-old Grenadier Yogendra Singh Yadav was the leading commando of the 'Ghatak' Platoon assaulting Tiger Hill. He volunteered to scale the snow-bound 1,000-foot vertical cliff face to fix rope routes. Though struck by multiple machine gun bullets in his shoulder and groin, he crawled to the first enemy bunker and lobbed a grenade, killing four enemy soldiers. He then charged the second bunker with his comrades, killing three more in close combat despite 15 bullet injuries, enabling the historic recapture of Tiger Hill.",
        "image_url_remote": "https://images.openai.com/static-rsc-4/x4Z9tDdSOYael9utKlzt3V0oqFALWRUYjMsbB83SthOpzGpmFK6N20KTiI30gTqhZQnoaOIZmpPEL70hHlkpIyojiBgKlQiBupD_j09So8blPNtw1k6F_xDBOUw6YVYa_3ncDe0dJR4c8fKzrsoFHc4sUaCNPNpHwsKwUx0oMMM?purpose=inline",
        "image_file": "20_yogendra_singh_yadav.jpg",
        "quote": "A commando's spirit knows no pain when Tiger Hill calls for the Tricolour."
    }
]

def download_image(url, target_path):
    try:
        req = urllib.request.Request(
            url,
            headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'}
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read()
            with open(target_path, 'wb') as f:
                f.write(data)
        print(f"  [DOWNLOAD OK] {target_path} ({len(data)} bytes)")
        return True
    except Exception as e:
        print(f"  [DOWNLOAD FAIL] {url}: {e}")
        return False

def update_database():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    img_dir = os.path.join(base_dir, 'static', 'img', 'heroes')
    os.makedirs(img_dir, exist_ok=True)

    db_path = os.path.join(base_dir, 'jai_hind_ki_sena.db')
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    # Clear old hero rows and re-insert fresh clean sequence
    cur.execute("DELETE FROM heroes")

    print(f"\n--- Downloading Images & Populating 20 Param Vir Chakra Heroes ---")
    for h in HEROES_DATA:
        img_target = os.path.join(img_dir, h['image_file'])
        local_web_path = f"/static/img/heroes/{h['image_file']}"
        
        # Download if not present
        if not os.path.exists(img_target) or os.path.getsize(img_target) < 1000:
            success = download_image(h['image_url_remote'], img_target)
            if not success:
                # fallback to remote url if download fails
                local_web_path = h['image_url_remote']

        cur.execute(
            """
            INSERT INTO heroes (id, name, rank_title, award, battle, service_branch, regiment, year, summary, citation, image_url, quote)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                h['id'],
                h['name'],
                h['rank_title'],
                h['award'],
                h['battle'],
                h['service_branch'],
                h['regiment'],
                h['year'],
                h['summary'],
                h['citation'],
                local_web_path,
                h['quote']
            )
        )
        print(f"  [INSERTED] #{h['id']} {h['name']} ({h['year']})")

    conn.commit()
    conn.close()
    print("--- Database Update Complete! 20 Heroes Stored! ---")

if __name__ == '__main__':
    update_database()
