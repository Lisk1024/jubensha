{
  "game_package": {
    "A_Public_Overview": {
      "title": "The Wax and the Wave",
      "themes": [
        "The Classroom at the End of the Corridor",
        "Candle",
        "Double"
      ],
      "count": "5 Players + 1 DM",
      "setting": "Aboard the *Nile Star*, a floating school drifting through the floodwaters in 1932. The upper deck features a narrow, swaying corridor that terminates at the Art Classroom. Tonight is the eve of the annual Exhibition.",
      "tone": "Suspense",
      "background": "The *Nile Star* houses five final-year students preparing the Exhibition. The centerpiece is a sculpture titled 'The Double,' attributed to Elara Vance. Tonight, a strict Candle Watch is in effect: lights are out in the corridor, and each student must leave a lit candle at their station to prove presence. The Art Classroom door is sealed with a wax drop over the keyhole; breaking the seal alerts the Head Teacher. The ship's rhythm is governed by engine cycles that cause predictable listing.",
      "incident": "At dawn, the seal on the Art Classroom is found melted and reformed. Inside, 'The Double' sculpture has been replaced with a crude plaster copy. The original is missing. The seal's wax bears a distinct lean. Accusations fly regarding who tampered with the seal and stole the work.",
      "public_cast": [
        "Elara Vance: Head Student, creator of 'The Double.'",
        "Elena Vance: Elara's identical twin, enrolled as a special exchange.",
        "Kael Thorne: Rival sculptor, known for resentment toward the Vances.",
        "Sera Idris: Chapel Monitor, custodian of the ceremonial candles.",
        "Tariq Hassan: Engineering apprentice, expert on the ship's movements."
      ],
      "question": "Who replaced the sculpture and tampered with the wax seal?",
      "decision": "The group must agree on a single suspect. A correct accusation preserves the Exhibition and restores the seal's integrity. An incorrect accusation triggers a disciplinary inquiry that expels the accused and scandals the school, while the culprit escapes. Silence or a tie results in a stalemate where the Exhibition is cancelled and all students are detained."
    },
    "B_DM_Guide": {
      "narrative_internals": {
        "truth": "Elena Vance swapped the sculpture and tampered with the seal. Motive: The sculpture 'The Double' is actually Elena's original work, stolen by Elara years ago. Elena swapped the display piece with a copy to expose Elara's fraud and reclaim her identity. Method: Elena used the 'Double' dynamic to impersonate Elara. She applied a wax scar to mimic Elara's distinctive facial scar, walked past Sera at 22:10 to establish Elara's presence in the corridor, then slipped to the classroom at 22:30. She melted the wax seal using a candle from the Chapel (stolen earlier), resealing it with the same wax. During the reseal, the ship listed to starboard, causing the fresh wax to lean port. Elena wiped the excess wax on her scarf and returned to the cabin, where Elara waited. Elena left her own candle unlit at her station, relying on the confusion and the fake sighting to secure Elara's alibi.",
        "theme_functions": [
          "The Classroom at the End of the Corridor: The door has a unique wax-drop seal. The corridor's narrow layout and terminal position mean the sway pattern is distinct here; the seal's lean only makes sense given the corridor's specific vibration during the list.",
          "Candle: The candle wax is the medium of the crime. The seal is made of Lotus Wax, rare and controlled by the Chapel. The wax was used to create a fake scar (proving impersonation) and to melt/reseal the lock. The unlit candle proves Elena was absent from her watch post.",
          "Double: The twins' resemblance allows the impersonation. The crime exploits the inability of witnesses to distinguish the sisters in the dim candlelight without checking for the scar. The 'Double' sculpture is also Elena's stolen work, driving the motive."
        ],
        "timeline": [
          {
            "fact_id": "F1",
            "time": "20:00",
            "action": "Exhibition setup complete. 'The Double' displayed. Head Teacher applies Lotus Wax seal to Art Classroom door. Ship is upright.",
            "observers": "All students."
          },
          {
            "fact_id": "F2",
            "time": "21:00",
            "action": "Candle Watch begins. Corridor lights extinguished. Students lit candles and took stations. Elara and Elena share Cabin 4, agreeing to stay together to avoid scrutiny. Elara intends to protect Elena from Kael's taunts.",
            "observers": "All."
          },
          {
            "fact_id": "F3",
            "time": "21:45",
            "action": "Elena secretly retrieves a spare Lotus Candle from the Chapel supply using a key she picked earlier. She hides it in her bag.",
            "observers": "None."
          },
          {
            "fact_id": "F4",
            "time": "22:00",
            "action": "Engine cycle shifts. Ship lists to Starboard. This list continues until 22:45. The corridor sways noticeably.",
            "observers": "Tariq (monitors engine), Sera (feels sway)."
          },
          {
            "fact_id": "F5",
            "time": "22:10",
            "action": "Elena, wearing Elara's ribbon and a wax-molded scar on her left cheek, steps into the corridor. She walks past Sera's station. Sera sees 'Elara' pass. Elena goes to the Art Classroom.",
            "observers": "Sera (sees 'Elara', assumes scar is real)."
          },
          {
            "fact_id": "F6",
            "time": "22:25",
            "action": "Inside the Classroom, Elena melts the seal with the Lotus Candle. She removes the sculpture and replaces it with the plaster copy hidden in her bag. She reseals the door. The fresh wax pool leans to Port due to the Starboard list.",
            "observers": "None."
          },
          {
            "fact_id": "F7",
            "time": "22:35",
            "action": "Elena exits the Classroom. She wipes excess Lotus Wax from her fingers onto her wool scarf. She returns to Cabin 4, removes the wax scar, and waits. Her candle at her station remains unlit and unburnt.",
            "observers": "None."
          },
          {
            "fact_id": "F8",
            "time": "22:45",
            "action": "Engine cycle stabilizes. Ship rights.",
            "observers": "Tariq."
          },
          {
            "fact_id": "F9",
            "time": "07:00",
            "action": "Discovery. Seal shows lean. Sculpture swapped. Elena's candle found unlit. Elara and Elena both claim they were in Cabin 4 all night.",
            "observers": "All."
          }
        ],
        "cast_matrix": [
          {
            "role": "Elara Vance",
            "known_facts": "I created the sculpture. I was in Cabin 4 with Elena from 21:00 to 07:00. I know Elena is struggling with my success, but I thought staying together would help. I know Sera saw me pass the corridor once, which must be Elena playing tricks.",
            "inference": "Elena might be jealous, but she would never sabotage me. Kael hates us both.",
            "secrets": "I know Elena has a history of breaking things when upset. I am hiding that the sculpture 'The Double' has always been a source of tension; Elena once claimed it was hers, but I dismissed it.",
            "success": "The group does not accuse me. OR The group accuses Kael."
          },
          {
            "role": "Elena Vance",
            "known_facts": "I swapped the sculpture. I used the wax scar to fool Sera. I resealed the door. My candle is unlit. Elara knows nothing. Kael is a fool who will blame Elara automatically. Tariq knows the ship's times, which could expose the timing if the seal is analyzed.",
            "inference": "The lean in the wax will prove the tampering happened during the list. I must hope no one checks the lean against the engine log.",
            "secrets": "I am the true creator of the sculpture. Elara stole my design five years ago. I swapped it to reveal the truth. I have wax residue on my scarf.",
            "success": "The group accuses Elara. OR The group accuses no one/ties."
          },
          {
            "role": "Kael Thorne",
            "known_facts": "The Vances are arrogant. Elara stole credit for Elena's work once, years ago. I saw a figure near the Art Classroom around 22:30, but the light was poor. I thought it was Elara. I have wax on my hands from working on my own piece, but it's clay wax, not Lotus.",
            "inference": "Elara is guilty. The seal was tampered with, and only she has the skill. Elena is too clumsy. Sera is easily fooled by pretty faces.",
            "secrets": "I hate the Vances, but I didn't do this. I want Elara expelled. I am hiding that I know about the old dispute over the sculpture's origin.",
            "success": "The group accuses Elara."
          },
          {
            "role": "Sera Idris",
            "known_facts": "I am the Chapel Monitor. I control the Lotus Candles. I saw Elara pass my station at 22:10. She had the ribbon and the scar. I checked the candles; Elena's candle is unlit and cold. Elara's candle is burnt low. The wax on the seal matches the Lotus supply.",
            "inference": "Elena was not at her post. If Elena wasn't at her post, she was the one near the classroom. But I saw Elara pass. The sisters are confusing people.",
            "secrets": "I noticed a faint sheen of wax on the scarf of the person who passed, but I assumed it was from the candle. I am reluctant to accuse Elara because she helps with the altar, but the evidence points to the twins.",
            "success": "The group accuses Elena. OR The group correctly identifies the impersonation."
          },
          {
            "role": "Tariq Hassan",
            "known_facts": "The ship lists to Starboard from 22:00 to 22:45. Anyone tampering with a liquid seal during this window will leave a lean to Port. The Art Classroom is at the end of the corridor; the sway is amplified there. I saw Kael loitering near the engine room at 22:00, but he could have walked to the corridor.",
            "inference": "If the seal leans Port, the tampering happened between 22:00 and 22:45. This aligns with Sera's sighting and the unlit candle. Kael is suspicious, but the timing fits the sisters too.",
            "secrets": "I overheard Elara and Elena arguing in the corridor at 20:30. Elara said, 'You won't ruin this again.' I am keeping this to myself to avoid drama, but it shows tension.",
            "success": "The group uses the timeline to catch the culprit. OR The group accuses the correct person based on the lean."
          }
        ],
        "evidence_matrix": [
          {
            "card_id": "C1",
            "release": "Round 1 Public",
            "recipient": "All",
            "content": "Photograph of the Art Classroom seal. The wax drop shows a distinct lean to the left (Port). A small smudge of wax is visible on the doorframe below the keyhole.",
            "reliability": "High. Objective visual record.",
            "links": "Supports F6 lean. Points to tampering during Starboard list."
          },
          {
            "card_id": "C2",
            "release": "Round 1 Public",
            "recipient": "All",
            "content": "Ship's Engine Log (Excerpt). 'Cycle Shift: 22:00 Starboard List commences. 22:45 Stabilization. List magnitude: Moderate. Corridor sway: Amplified at aft/Classroom end.'",
            "reliability": "High. Official record.",
            "links": "Correlates F4/F8 with C1 lean. Defines window 22:00-22:45."
          },
          {
            "card_id": "C3",
            "release": "Round 2 On Request",
            "recipient": "Player who examines the seal or asks Sera about wax",
            "content": "Laboratory Note from Chemistry Lab. 'Wax sample from seal analyzed. Composition: Lotus Wax with gold flake. Source: Exclusive to Chapel ceremonial candles. Smudge on doorframe matches wax on scarf fiber found near Classroom vent.'",
            "reliability": "High. Scientific analysis.",
            "links": "Confirms Lotus Wax (F6). Links wax to scarf (F7). Scarlet evidence."
          },
          {
            "card_id": "C4",
            "release": "Round 2 On Request",
            "recipient": "Player who checks candle stations or questions Sera",
            "content": "Candle Station Report. 'Elara's Candle: Lit, burn level consistent with 21:00-07:00. Elena's Candle: Unlit. Wick dry. Wick shows no heat discoloration. Candle has been moved; base dust pattern disturbed.'",
            "reliability": "High. Physical inspection.",
            "links": "Proves Elena absent from post (F7). Contradicts alibi."
          },
          {
            "card_id": "C5",
            "release": "Round 3 On Request",
            "recipient": "Player who confronts twins about scar or identity",
            "content": "Medical/Portrait Reference. 'Elara Vance: Congenital scar on left cheek, visible above jawline. Elena Vance: No facial scars. Twins distinguishable in direct light by scar. In candlelight, scar may be missed without close inspection.'",
            "reliability": "High. Established fact.",
            "links": "Exposes impersonation (F5). Sera's sighting of scar proves it was Elena wearing wax."
          }
        ],
        "dm_script": {
          "setup": {
            "SAY-01": "Welcome to the *Nile Star*. The air is thick with humidity and tension. Tomorrow is the Exhibition, the culmination of five years. Tonight, the Candle Watch is in effect. The corridor is dark, lit only by the swaying candles. You are the students of the Art program. A theft has occurred. The centerpiece sculpture is gone, replaced by a mockery, and the seal on the door is broken. You must find the culprit before the Head Teacher's inquiry at dawn. Trust is scarce. Lies are easy in the dark. You have three rounds of investigation to share information, examine evidence, and build your case. At the end, you will vote. Read your booklets now. The DM will not read your private secrets."
          },
          "rounds": {
            "SAY-02": "Round 1: The Scene. The seal and the sculpture are the focus. Discuss the state of the seal and the missing work. The DM releases Cards C1 and C2 to all players. You may share your private knowledge of the ship, the wax, and the candles. Ask questions. Who was where? What do you know about the seal's lean? 10 minutes."
          },
          "SAY-03": "Round 2: The Evidence. The investigation deepens. You may request specific evidence by name or topic. To receive Card C3, ask the DM to inspect the seal wax or the doorframe. To receive Card C4, ask to check the candle stations or question Sera about the wax supply. To receive Card C5, ask to verify the twins' distinguishing features or examine a portrait. The DM reads the requested cards aloud to the group. 10 minutes.",
            "rules": "Players may lie about their private knowledge, but the DM will note lies. Evidence cards cannot be forged. If a player requests evidence they don't have, the DM reads it to all."
          },
          "SAY-04": "Round 3: Confrontation. The time for speculation is over. Press your suspects. Defend yourselves. The DM allows private whispers for 2 minutes (bargaining), then resumes open discussion. You must prepare your accusations. 10 minutes.",
            "rules": "Bargaining is allowed but the DM hears all whispers and will enforce rules against collusion that breaks the game structure."
          },
          "vote": {
            "SAY-05": "Final Ballot. Each player writes the name of one suspect on a slip. You may write 'None' if you believe the culprit is outside the cast or cannot be determined. The DM collects the slips. Do not show your slip to others. Silence now.",
            "thresholds": "The DM tallies the votes. The suspect with the most votes is the group's decision. If there is a tie for first place, or if 'None' wins, the decision is a Stalemate."
          },
          "rulings": {
            "SAY-06": "The DM reads the outcome. The DM announces the successes for each role based on the decision and private conditions. The DM reads the Solution block.",
            "scoring": "Correct Accusation: Group wins. Successes: Elara (if not accused), Elena (Fail), Kael (Fail), Sera (Win if Elena accused), Tariq (Win). Incorrect Accusation: Group loses. Stalemate: Group loses. Private successes apply regardless of group outcome where specified."
          }
        }
      }
    },
    "C_Private_Booklets": {
      "Elara_Vance": {
        "name": "Elara Vance",
        "text": "You are the Head Student. 'The Double' is your masterpiece, or so the world believes. You and your twin Elena share Cabin 4. Elena has always been overshadowed by your talent, and jealousy simmers beneath her quiet demeanor. You insisted on keeping her close tonight, fearing Kael's provocations might push her to extremes.\n\n**What you know:** You and Elena were in Cabin 4 from 21:00 until dawn. You remember Elena fretting over the candle. You know Sera saw someone pass the corridor at 22:10; you assume it was Elena sneaking out, perhaps to vent her frustration, but you didn't see the face. You are certain Elena did not touch the sculpture. You know Kael despises you, but you also know he lacks your skill. You suspect Kael might frame you.\n\n**Secret:** You know that years ago, Elena claimed she helped design the original concept for 'The Double,' but you dismissed it. You fear this old grievance might resurface, but you are convinced Elena is innocent of this theft. You are hiding the argument you had with Elena at 20:30, where she warned you, 'If you steal my glory once, I'll take it all back.'\n\n**Lie you may tell:** You can claim you never saw Elena leave the cabin, reinforcing the alibi that you were together the whole time. If pressed, you can insist the sighting at 22:10 was a mistake by Sera.\n\n**First Question:** Ask Sera, 'Who did you see pass at 22:10? Was it Elena or me?'\n\n**Success:** You succeed if the group does not accuse you. You also succeed if the group accuses Kael."
      },
      "Elena_Vance": {
        "name": "Elena Vance",
        "text": "You are Elena Vance. Elara stole your work five years ago, co-opting your design for 'The Double' and presenting it as her own. The school only knows one Vance. Tonight, you have your revenge. You swapped the sculpture with a plaster copy you made in secret. You want Elara exposed as a fraud, or at least humiliated.\n\n**What you know:** You executed the swap at 22:30. You used a Lotus Candle stolen from the Chapel to melt the seal. You wore Elara's ribbon and applied a wax scar to your cheek to pass Sera as Elara at 22:10. You resealed the door, and the wax leaned as you worked. You wiped the wax on your scarf. You returned to the cabin. Your candle at the station is unlit. You know Elara believes you stayed in the cabin. You know Kael will blame Elara.\n\n**Secret:** You have wax residue on your scarf. You know the engine list creates a lean in the wax; you hope no one connects the lean to the timing. You are the true creator of the sculpture. You are willing to burn your reputation to expose Elara's theft.\n\n**Lie you may tell:** You can maintain the alibi that you and Elara were together in the cabin all night. You can claim you never left. You can blame Elara, suggesting she did it to frame you, using your resemblance.\n\n**First Question:** Ask Tariq, 'Does the wax lean tell you anything about when the seal was broken?'\n\n**Success:** You succeed if the group accuses Elara. You also succeed if the group reaches a Stalemate or accuses no one."
      },
      "Kael_Thorne": {
        "name": "Kael Thorne",
        "text": "You are Kael Thorne. You have fought for years against the Vance monopoly on the Art program. Elara's 'Double' is a cliché, and you suspect she stole the idea from Elena long ago. You want the Vances to fall. You saw a figure near the Art Classroom around 22:30, but the light was poor. It looked like Elara. You did not act, hoping the theft would do what you could not.\n\n**What you know:** You have wax on your hands from working on your own clay piece, but it's standard clay wax, not Lotus. You know Elara has the skill to manipulate a wax seal. You suspect Elara swapped the sculpture to create a distraction or to test the security. You know Sera is easily charmed by Elara. You know Tariq tracks the ship's movements.\n\n**Secret:** You know about the old dispute over the sculpture's origin. You have kept quiet to avoid being dragged into family drama, but the theft gives you leverage. You are hiding that you saw Elara near the classroom, as you don't want to be seen as a stalker.\n\n**Lie you may tell:** You can claim the figure you saw was definitely Elara. You can suggest Elara staged the theft to gain sympathy. You can deny knowing about the old dispute if asked directly, though whispers may betray you.\n\n**First Question:** Ask Elara, 'Why would you need to swap your own sculpture? Was the original flawed?'\n\n**Success:** You succeed if the group accuses Elara."
      },
      "Sera_Idris": {
        "name": "Sera Idris",
        "text": "You are Sera Idris, Chapel Monitor. You guard the Lotus Candles, rare and sacred, used only for the seal and the altar. You took your duty seriously. At 22:10, you saw Elara pass your station. She wore the ribbon and had the scar on her cheek. You are certain it was Elara. However, at dawn, you found Elena's candle unlit and cold. This is impossible if they were both watching. Someone tampered with the seal, and the wax is Lotus.\n\n**What you know:** You control the candle supply. No one took a candle except the standard issue. You know the wax on the seal matches the Lotus supply. You noticed a faint sheen on the scarf of the person who passed, but you assumed it was candle grease. You suspect the twins are using their resemblance to confuse everyone. You know Elara helps in the Chapel, but she has no authority over the candles.\n\n**Secret:** You noticed the scarf sheen. If pressed, you can admit it. You are reluctant to accuse Elara because she is usually respectful, but the evidence of the unlit candle points to Elena's absence. You are hiding that you found a small piece of wax on the vent near the classroom, matching the Lotus type.\n\n**Lie you may tell:** You can insist the person you saw was unquestionably Elara, emphasizing the scar. You can downplay the scarf sheen as insignificant.\n\n**First Question:** Ask Elena, 'Your candle is unlit. Where were you during the watch?'\n\n**Success:** You succeed if the group accuses Elena. You also succeed if the group correctly identifies the impersonation."
      },
      "Tariq_Hassan": {
        "name": "Tariq Hassan",
        "text": "You are Tariq Hassan, Engineering apprentice. You understand the *Nile Star*'s rhythms better than anyone. You know the ship lists to Starboard from 22:00 to 22:45. The Art Classroom is at the end of the corridor; the sway is amplified there. Any liquid sealed during that window will lean to Port. You saw Kael near the engine room at 22:00, but he could have moved to the corridor. You overheard Elara and Elena arguing at 20:30.\n\n**What you know:** The lean in the seal proves the tampering happened during the list, between 22:00 and 22:45. This timing aligns with Sera's sighting and the window of the unlit candle. You know the wax lean is a physical fact that cannot be lied about. You suspect the twins are involved because of the argument and the confusion.\n\n**Secret:** You overheard Elara saying, 'You won't ruin this again,' to Elena. You are keeping this to yourself to avoid gossip, but it proves tension. You are hiding that you noticed Kael's clay wax on his hands is different from the Lotus wax, which might clear Kael if someone suspects him.\n\n**Lie you may tell:** You can claim the list timing is irrelevant to the seal. You can suggest the lean is a manufacturing defect. You can deny overhearing the argument.\n\n**First Question:** Ask the group, 'Does the lean in the seal match the direction of the list at 22:00?'\n\n**Success:** You succeed if the group accuses the correct person based on the timeline evidence. You also succeed if the group uses the lean to solve the case."
      }
    },
    "D_Evidence_Cards": {
      "C1": {
        "id": "C1",
        "label": "Round 1 Public",
        "text": "PHOTOGRAPH: Art Classroom Seal.\nVisual: A close-up of the brass keyhole. A globule of yellow wax has been dropped over the key and onto the frame. The wax is not vertical; it pools and leans distinctly to the left (Port). Below the keyhole, a smudge of wax runs down the frame. The doorframe wood is dark mahogany.\nCaption: 'Seal state at 07:00. Lean noted.'"
      },
      "C2": {
        "id": "C2",
        "label": "Round 1 Public",
        "text": "SHIP'S ENGINE LOG (Excerpt)\nDate: 14 October 1932\nCycle Status: Normal.\n20:00 - Cycle A stable. Ship upright.\n21:00 - Cycle A maintenance. Lights dim.\n22:00 - Cycle Shift to B. Starboard List commences. Magnitude: Moderate.\n22:45 - Stabilization complete. Ship upright.\nNote: Corridor sway amplified at aft sections, particularly Art Classroom end due to length of deck."
      },
      "C3": {
        "id": "C3",
        "label": "Round 2 On Request (Seal/Wax Analysis)",
        "text": "LABORATORY NOTE: Chemistry Lab.\nSubject: Wax Sample from Art Classroom Seal.\nAnalysis: Composition identified as Lotus Wax infused with gold flake. Source verification: This composition is exclusive to the Chapel ceremonial candles. No other wax stock on board matches.\nAdditional: Fiber analysis of smudge on doorframe indicates wool scarf origin. Wax residue on fiber matches seal composition. Scarf fiber recovered near Classroom ventilation grille."
      },
      "C4": {
        "id": "C4",
        "label": "Round 2 On Request (Candle Stations)",
        "text": "CANDLE STATION REPORT\nInspector: Sera Idris.\nElara Vance Station: Candle lit. Burn level: 4 inches consumed. Wick charred. Consistent with continuous burn from 21:00 to 07:00.\nElena Vance Station: Candle unlit. Wick dry and white. No heat discoloration. Base dust pattern disturbed, indicating candle was handled or moved after placement. Conclusion: Station was unattended."
      },
      "C5": {
        "id": "C5",
        "label": "Round 3 On Request (Twins/Identity)",
        "text": "MEDICAL/PORTFOLIO REFERENCE\nSubject: Vance Twins.\nElara Vance: Distinct congenital scar on left cheek, extending from jawline to cheekbone. Visible in all lighting. No prosthetics required.\nElena Vance: No facial scars. Skin clear.\nDistinguishing Note: In direct light, scar is definitive. In dim candlelight, scar may be obscured unless inspected closely. Wax or paint can simulate scar appearance from a distance."
      }
    },
    "E_Sealed_Solution": {
      "verdict": "Elena Vance is the culprit.",
      "reconstruction": "The central question is who replaced the sculpture and tampered with the seal. The answer is Elena Vance.\n\n1. **Timing and Mechanism:** Card C1 shows the seal wax leans to Port. Card C2 establishes the ship lists to Starboard from 22:00 to 22:45, causing liquids to lean Port. Therefore, the seal was melted and reformed between 22:00 and 22:45. This is the only window that produces the observed lean.\n\n2. **Access and Material:** Card C3 confirms the seal is made of Lotus Wax, exclusive to the Chapel. The smudge on the doorframe matches a wool scarf fiber. This proves the culprit used a Lotus Candle and wiped wax on a scarf.\n\n3. **Alibi Break:** Card C4 proves Elena's candle station was unlit and the candle was moved. Elena was absent from her post. Elara's candle was lit, supporting her presence at her post (or that someone tended it). Since the swap happened during the window when Elena was absent, Elena had opportunity.\n\n4. **Impersonation:** Sera claims to have seen Elara pass at 22:10. Card C5 explains the twins are distinguished by Elara's scar. In dim light, a wax scar could mimic Elara. Elena applied a wax scar (using the Lotus Wax from the candle) to impersonate Elara. She passed Sera at 22:10 to establish an alibi that 'Elara' was in the corridor, diverting suspicion or covering her tracks. She then went to the Classroom. She wiped the excess wax on her scarf, leaving the fiber evidence (C3). She resealed the door during the list (F6), creating the lean. She returned to the cabin, leaving her candle unlit. The 'Double' dynamic allowed this impersonation; without the twin resemblance, Sera would not have been fooled by a wax scar alone, and the alibi swap would not work.\n\n5. **Motive:** Elena is the true creator of 'The Double.' Elara stole her design. Elena swapped the sculpture to expose Elara's fraud or retaliate for the theft. The 'Double' theme drives the motive and the method.\n\n6. **Exclusion of Others:** Kael has clay wax (not Lotus) and no access to the Chapel candle. Elara was in the cabin; her candle is lit, and she lacks the means to impersonate herself. Sera has no motive and no opportunity to enter the corridor without notice. Tariq has no motive and his knowledge points to the timing.\n\n**Rival Explanation:** The strongest rival is that Elara committed the act. However, Elara's candle is lit, and she has the scar, so she wouldn't need wax to impersonate herself. If Elara did it, the scarf evidence and unlit candle point away from her. The lean proves the timing, which fits Elena's absence. The impersonation explains Sera's error. The only explanation consistent with all evidence is Elena's impersonation and swap.\n\n**Outcomes:** If the group accuses Elena, the truth is revealed. Elara's theft is exposed, but the Exhibition is saved. If the group accuses Elara, Kael's frame succeeds, and Elara is expelled unjustly. If the group stalls, the scandal remains unresolved.",
      "success_announcements": "The DM reads: 'The DM announces successes. Elara: [Result based on vote]. Elena: [Result based on vote]. Kael: [Result based on vote]. Sera: [Result based on vote]. Tariq: [Result based on vote].'"
    }
  }
}