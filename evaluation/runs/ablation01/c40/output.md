{
  "game_package": {
    "A_Public_Overview": {
      "title": "Shadows of the Double",
      "themes": [
        "The Classroom at the End of the Corridor",
        "Candle",
        "Double"
      ],
      "players": 5,
      "dm": true,
      "setting": "Aboard the SS Ma'at, a floating school on the Nile, 1932. The annual exhibition of student work is hours away. The upper deck features a narrow, dimly lit corridor that terminates at the secluded Art Classroom.",
      "tone": "Suspense",
      "background": "The SS Ma'at drifts toward Luxor, carrying the elite of Egyptian and British students. Tonight, the Annual Exhibition will determine the winner of the Pharaoh's Prize. The Art Classroom at the End of the Corridor is the heart of preparation, a place of intense rivalry and secrecy. Rumors of a forbidden 'Double' tradition—a wax effigy believed to steal the spirit of the artist's rival—have circulated, dismissed as superstition by most.",
      "incident": "At 19:30, ten minutes before the Headmaster's address, Diana Vance rushed into the salon screaming. She had gone to the Classroom at the End of the Corridor to fetch Julian Vance, the favorite for the prize. The door was unlocked. Inside, sitting at Julian's easel, was a figure in Julian's clothes, holding his chisel. Diana struck the figure with her lamp; the arm shattered, spilling wax and sand. It was not Julian. It was a grotesque wax Double. The real Julian was found moments later, locked out in the corridor, hysterical and claiming someone had barred him from his own workspace. The Exhibition is halted. The Headmaster demands to know who created the Double and framed Julian before the students are dispersed.",
      "public_cast": [
        "Julian Vance: Star student, favorite for the prize.",
        "Arthur Pendelton: Rival artist, skilled but erratic.",
        "Beatrice Hale: School nurse and custodian of medical supplies.",
        "Cedric Thorne: Head Prefect, responsible for corridor security.",
        "Diana Vance: Julian's younger sister and discoverer of the Double."
      ],
      "question": "Who created the wax Double and framed Julian Vance?",
      "decision": "Vote for the creator of the Double. Then vote on the consequence: Expel the creator, or Expose the Prefect's negligence if the creator is caught but Cedric failed his duty.",
      "opening_script": "SAY_01: Welcome to the SS Ma'at. The Nile waters are calm, but tensions run high. The Annual Exhibition is everything to us tonight. Julian Vance was moments from glory when disaster struck. The Classroom at the End of the Corridor now holds a nightmare: a wax Double wearing Julian's face and clothes. Julian claims he was locked out. The Headmaster has gathered you. You have two rounds to uncover the truth. Speak, investigate, and guard your secrets. If the creator is not found, the exhibition is cancelled, and reputations will be ruined forever. Remember: the corridor is narrow, sounds carry, and the candlelight flickers. Let the inquiry begin."
    },
    "B_DM_Guide": {
      "backstory": "Arthur Pendelton, obsessed with winning the Pharaoh's Prize, devised a plan to disqualify Julian Vance. Knowing the Headmaster's superstition regarding 'Doubles,' Arthur intended to frame Julian for practicing the forbidden art. Arthur stole high-grade medical stearin wax from Beatrice Hale's supply cabinet, exploiting a moment when she was distracted. Using the Art Classroom at the End of the Corridor after hours, Arthur melted the wax with a standard exhibition candle, sculpting a Double using a cast of Julian's face he had secretly made weeks prior. He dressed the Double in Julian's spare uniform, which he had tricked Julian into lending him earlier under the guise of 'studying the drape.' At 19:15, Arthur placed the Double in the chair, positioned the candle nearby to create a flickering atmosphere, and locked the door from the inside using a hairpin trick through the keyhole mechanism he had observed. He then dragged the door shut from the corridor and slipped away. The real Julian, returning with a sketch, found the door locked and banged on it. Cedric Thorne, the prefect, was supposed to be on watch but had slipped away to smoke behind the engine cover. Cedric heard the lock click and Julian's banging but said nothing to avoid trouble. Diana Vance, holding a spare key, opened the door to help Julian and discovered the Double. The heat from the candle had begun to soften the wax, revealing the seam at the jawline.",
      "theme_functions": {
        "The Classroom at the End of the Corridor": "Provides isolation for the crime. The narrow corridor amplifies sound, making the lock click and Julian's banging audible to Cedric. The dead-end layout means Arthur must pass Cedric or time his exit carefully. The room's heat retention accelerates the candle's effect on the wax.",
        "Candle": "The heat source used to melt the wax. The candle's proximity to the Double causes the wax to soften and reveal the seam over time, creating a timer for discovery. The candle wick matches the specific school issue, but the trim marks indicate artistic scissors.",
        "Double": "The mechanism of the frame. A wax effigy designed to exploit superstition. Requires artistic skill (mold/cast), access to the victim's likeness, and specific wax properties. The Double's existence proves premeditation and links to the maker's skill and materials."
      },
      "timeline": [
        {
          "id": "F1",
          "time": "18:00–18:20",
          "actor": "Arthur Pendelton",
          "action": "Steals medical stearin wax block from Beatrice's supply cabinet. Leaves a smudge of grease on the cabinet handle.",
          "object": "Wax block moves from Cabinet to Arthur's pocket.",
          "observer": "None."
        },
        {
          "id": "F2",
          "time": "18:30–19:00",
          "actor": "Arthur Pendelton",
          "action": "In Classroom at End of Corridor. Uses exhibition candle to melt wax. Applies melted wax to Julian face cast. Trims wick with personal art scissors. Paints face.",
          "object": "Wax becomes Double. Candle burns 3 inches. Wick bears scissor marks.",
          "observer": "None."
        },
        {
          "id": "F3",
          "time": "19:05–19:15",
          "actor": "Arthur Pendelton",
          "action": "Dresses Double in Julian's spare uniform (borrowed earlier). Places Double in chair. Lights candle on nearby table. Locks door from inside using hairpin trick through keyhole.",
          "object": "Double placed. Door Locked. Candle lit.",
          "observer": "None."
        },
        {
          "id": "F4",
          "time": "19:15–19:25",
          "actor": "Julian Vance",
          "action": "Arrives at Corridor end. Finds door locked. Bangs on door. Shouts for help.",
          "object": "Julian locked out. Door remains locked.",
          "observer": "Cedric Thorne hears lock click at 19:15 and banging from 19:16. Cedric is hiding behind engine cover, not at post."
        },
        {
          "id": "F5",
          "time": "19:25–19:30",
          "actor": "Diana Vance",
          "action": "Arrives with spare key. Opens door. Sees Double. Candle heat has softened wax jaw; seam is visible. Diana strikes figure, breaking arm.",
          "object": "Door Unlocked. Double damaged. Wax spills. Seam revealed.",
          "observer": "Julian sees Diana open door."
        }
      ],
      "cast_knowledge": {
        "Julian": {
          "acts": "F4 (Locked out, banging).",
          "witnessed": "Saw shadow with flickering light in corridor at 18:50, assumed it was Cedric on rounds.",
          "inference": "Someone was in corridor before I was locked out. Maybe the culprit set the trap.",
          "secret": "Julian lent his spare uniform to Arthur at 17:00, thinking Arthur was studying fabric folds. Julian is afraid to admit this looks like collusion.",
          "lie": "Claims he never gave his clothes to anyone.",
          "unknown": "Does not know Arthur made the Double. Does not know Cedric heard him.",
          "success": "Accuse Arthur correctly AND reveal Arthur had the clothes (via Diana's trade or evidence)."
        },
        "Arthur": {
          "acts": "F1, F2, F3. Made Double. Stole wax. Locked door.",
          "secret": "Culprit. Has wax smudge on cuff. Has art scissors with wax residue. Cast hidden in hollow easel leg.",
          "lie": "Claims he was in the library sketching from 18:00 to 19:30. Denies taking wax. Denies locking door.",
          "unknown": "Does not know Beatrice saw him near cabinet. Does not know Cedric heard lock.",
          "success": "Avoid accusation. OR if accused, prove Cedric is the culprit (Cedric heard lock, Cedric has key access)."
        },
        "Beatrice": {
          "acts": "On duty. Distracted at 18:10 by a student with a scraped knee.",
          "secret": "Medical log shows wax theft. Beatrice saw Arthur's silhouette in the cabinet mirror at 18:05. Beatrice has a soft spot for Arthur and suppressed the theft report.",
          "lie": "Claims she checked the log and nothing is missing. Denies seeing Arthur.",
          "unknown": "Does not know Arthur used the wax for a Double. Does not know about the clothes.",
          "success": "Keep log secret. OR if log revealed, prove Arthur stole it but was forced (false claim) or shift blame to Julian."
        },
        "Cedric": {
          "acts": "F4 (Heard lock/banging). Absent from post.",
          "secret": "Cedric was smoking behind engine cover. Heard distinct lock click at 19:15 and Julian banging. Cedric has the master key but didn't use it. Cedric fears expulsion for negligence.",
          "lie": "Claims he was at the corridor midpoint the whole time. Claims he heard nothing until the scream.",
          "unknown": "Does not know Arthur made Double. Does not know Diana had key.",
          "success": "Maintain cover story. OR if exposed, convince group that Julian locked himself in by accident."
        },
        "Diana": {
          "acts": "F5 (Discovery).",
          "secret": "Diana has the spare key. Diana saw Arthur borrowing Julian's uniform at 17:00. Diana noticed the seam on the Double immediately. Diana fears Julian is involved.",
          "lie": "Claims she got the key from the Headmaster. Denies seeing Arthur borrow clothes.",
          "unknown": "Does not know Arthur is the maker. Does not know about wax theft.",
          "success": "Protect Julian's reputation. OR Accuse Arthur correctly."
        }
      },
      "evidence_register": [
        {
          "card": "C1",
          "round": 1,
          "trigger": "Release at start of Round 1.",
          "observation": "Lab analysis of wax spill. Material is high-grade medical stearin, sourced exclusively from the Medical Supply Cabinet. Contains trace of lanolin used in nursing casts.",
          "fact_ids": "F1",
          "guaranteed": true
        },
        {
          "card": "C2",
          "round": 1,
          "trigger": "Release at start of Round 1.",
          "observation": "Candle found near Double. Wick is trimmed at a 45-degree angle with precision art scissors. Wax pool shows figure sat for at least 15 minutes before discovery (pool depth).",
          "fact_ids": "F2, F5",
          "guaranteed": true
        },
        {
          "card": "C3",
          "round": 2,
          "trigger": "Released if Cedric is accused or Beatrice reveals log.",
          "observation": "Medical Log Book. Entry for stearin block is missing. Margin note: 'Arthur Pendelton seen near cabinet 18:05.' (Only visible if DM marks card as revealed to Beatrice's knowledge).",
          "fact_ids": "F1",
          "guaranteed": false
        },
        {
          "card": "C4",
          "round": 2,
          "trigger": "Released if Julian is questioned about clothes or Diana trades secret.",
          "observation": "Uniform tag inside Double. Embroidered 'J.V.' Tag is pinned, not sewn, indicating temporary attachment. Stiffness suggests uniform was borrowed and returned recently.",
          "fact_ids": "F3, Julian_Secret",
          "guaranteed": false
        },
        {
          "card": "C5",
          "round": 2,
          "trigger": "Released at start of Round 2.",
          "observation": "Mold fragment recovered from Classroom drain. Shows impression of ear with unique scar pattern matching Julian. Clay type is artist's grade, found only in art supplies.",
          "fact_ids": "F2",
          "guaranteed": true
        }
      ],
      "public_script": {
        "SAY_02": "Round 1 begins. You have 15 minutes to discuss and share information. Remember, you may lie, but the evidence will not. The DM will release Evidence C1 and C2 now.",
        "SAY_03": "Round 1 ends. Round 2 begins. You have 15 minutes. You may now accuse a player of creating the Double. If you accuse, that player must defend. The DM will release Evidence C5 now.",
        "SAY_04": "Round 2 ends. We proceed to the vote. Each player secretly writes the name of the creator of the Double. You may also vote on the consequence: Expel, or Expose Cedric if you believe Cedric failed his duty. Place ballots in the envelope.",
        "SAY_05": "Ballots cast. The DM will tally. Silence and abstentions count as 'No finding.' If no majority is reached, the default is 'Failure: Exhibition Cancelled, No one punished.'"
      },
      "running_order": {
        "durations": "Setup 5 min. Round 1 15 min. Round 2 15 min. Vote 5 min. Reveal 10 min. Total ~50 min.",
        "distribution": "Give A, C, and relevant D cards to players. Keep B and E sealed. Read SAY_01. Distribute Booklets.",
        "trading": "Players may trade secrets freely. DM enforces that private card text cannot be read by others unless traded verbally or card physically passed with DM consent.",
        "releases": "Read SAY_02, distribute C1/C2. Read SAY_03, distribute C5. C3/C4 released only via triggers. If trigger occurs, DM distributes card to table.",
        "early_solution": "If a player proposes a full solution before vote, pause for 2 minutes for defenses. If solution holds, skip to vote. If not, resume.",
        "stall_prompt": "SAY_06: Time is running out. The Headmaster waits. The wax is cooling. What remains unspoken? Check the candle wick. Check the log. Check the corridor sounds."
      },
      "dm_only_key": {
        "lock_decisions": "DO NOT SHOW THIS SECTION TO PLAYERS. KEEP SEPARATED.",
        "acceptable_findings": {
          "creator": "Arthur Pendelton.",
          "mechanism": "Arthur stole medical wax (C1, Beatrice log), used candle to melt (C2), sculpted Double using mold (C5), dressed in Julian's borrowed clothes (C4, Diana secret), locked door (Cedric secret).",
          "motive": "Frame Julian for forbidden Double ritual to disqualify him."
        },
        "scoring_key": {
          "vote_aggregation": "Tally votes for each name. Highest vote wins accusation. If tie, no accusation. For consequence, tally Expel vs Expose Cedric.",
          "judge_equivalents": "Arthur = Creator. 'Pendelton' accepted. 'Rival' accepted if Arthur is only rival.",
          "wrong_answers": "Any other name is wrong. 'Julian' is wrong. 'Beatrice' is wrong. 'Cedric' is wrong.",
          "silence_abstention": "Count as no vote. Does not contribute to majority.",
          "thresholds": "Accusation requires >50% of votes cast (e.g., 3 out of 5). Consequence requires >50% of votes cast.",
          "endings": [
            {
              "condition": "Accusation is Arthur AND Consequence is Expel.",
              "outcome": "Success. Arthur is expelled. Julian wins the exhibition. Cedric reprimanded but safe.",
              "text": "SAY_E1: The evidence is irrefutable. Arthur Pendelton's wax, his scissors, his lock. You have saved the exhibition. Julian takes his place. The Double crumbles into the Nile."
            },
            {
              "condition": "Accusation is Arthur AND Consequence is Expose Cedric.",
              "outcome": "Partial Success. Arthur expelled. Cedric exposed for negligence, expelled.",
              "text": "SAY_E2: Arthur is guilty, but the Prefect's silence doomed him. Cedric heard the lock and did nothing. Both fall. The corridor claims its due."
            },
            {
              "condition": "Accusation is Wrong OR No Accusation.",
              "outcome": "Failure. Exhibition cancelled. Reputations ruined.",
              "text": "SAY_E3: You failed to pierce the shadows. The Headmaster disperses the students. The truth remains in the wax. Julian is disgraced by association. The Nile keeps its secrets."
            }
          ],
          "individual_success": {
            "Julian": "Accusation is Arthur. (Success if Arthur accused).",
            "Arthur": "Accusation is not Arthur. OR Accusation is Cedric. (Success if he avoids blame or frames Cedric).",
            "Beatrice": "C3 not revealed. OR Accusation is not Beatrice. (Success if log stays secret and she is safe).",
            "Cedric": "Accusation is not Cedric. AND Consequence is not Expose Cedric. (Success if he keeps cover).",
            "Diana": "Accusation is Arthur. (Success if Julian is vindicated)."
          }
        }
      }
    },
    "C_Private_Booklets": {
      "Julian_Vance": {
        "name": "Julian Vance",
        "role": "Star Artist",
        "background": "You are the Pharaoh's Prize favorite. Your work is flawless. Tonight was to be your triumph. Instead, you are standing in the corridor, shivering, accused of a crime you didn't commit.",
        "memory": "At 17:00, Arthur asked to borrow your spare uniform to study how fabric drapes on a mannequin. You lent it, feeling generous. You kept the receipt in your pocket. At 18:50, you returned to the Classroom at the End of the Corridor. You saw a shadow in the narrow corridor holding a flickering light. You assumed it was Cedric on rounds and didn't shout. You reached the door at 19:15. It was locked. You banged and shouted. Someone must have heard. Then Diana opened the door.",
        "secret": "You lent Arthur your spare uniform. If Arthur made the Double, he had access to your clothes because of you. You fear this makes you complicit. You have not told anyone about the loan.",
        "permitted_cover": "You can lie and say you never gave your uniform to Arthur. But Diana may contradict you.",
        "goal": "Prove you did not make the Double. Find who locked you out. Protect your reputation. Arthur is your rival; he has motive. Cedric was supposed to be watching; did he fail?",
        "success_test": "The group accuses Arthur Pendelton as the creator."
      },
      "Arthur_Pendelton": {
        "name": "Arthur Pendelton",
        "role": "Rival Artist",
        "background": "You are the second-best artist. You've always been in Julian's shadow. Tonight, you acted to ensure he couldn't win. You created the Double to frame him for the forbidden ritual. Now, you must survive the inquiry.",
        "memory": "At 18:05, you crept to the medical cabinet. Beatrice was distracted. You grabbed a block of medical stearin wax. It was perfect for the Double. Back in the Classroom at the End of the Corridor, you used the exhibition candle to melt the wax. The heat was intense. You applied the wax to Julian's cast. You trimmed the wick with your art scissors. At 19:10, you dressed the Double in Julian's uniform—the one he foolishly lent you. You placed the figure, lit the candle, and locked the door from the inside using the hairpin trick. You slipped away. You heard Julian banging. You stayed hidden.",
        "secret": "You made the Double. You stole the wax. You locked the door. You have wax smudge on your left cuff and your scissors are in your bag.",
        "lie": "You claim you were in the library sketching from 18:00 to 19:30. You deny taking wax. You deny locking the door.",
        "goal": "Avoid accusation. Frame Cedric if possible; he has the master key and was on duty. Or frame Julian for making it himself to gain sympathy.",
        "success_test": "The group does NOT accuse you. OR The group accuses Cedric."
      },
      "Beatrice_Hale": {
        "name": "Beatrice Hale",
        "role": "School Nurse",
        "background": "You manage the medical supplies. You know the value of stearin wax. You also know Arthur Pendelton has been... unwell in his ambitions. You have suppressed a report. You must protect your discretion.",
        "memory": "At 18:05, you glanced up and saw Arthur's silhouette in the cabinet mirror, reaching for the wax block. You looked away. Arthur owes you a favor from last month's incident. At 18:10, you treated a scraped knee. You checked the log later, but the entry for the wax block is missing. You assumed Arthur would return it or hide the theft. You have not reported the discrepancy.",
        "secret": "The medical log shows the wax is missing. You saw Arthur near the cabinet. You are withholding this to protect Arthur, or yourself, from trouble.",
        "lie": "You claim the log is complete. You deny seeing Arthur.",
        "goal": "Keep the log secret. If forced, claim the wax was taken by Julian for a sculpture. Shift suspicion away from Arthur if you can, or ensure you aren't blamed for the theft.",
        "success_test": "The log (C3) is NOT revealed. OR The group does NOT accuse you."
      },
      "Cedric_Thorne": {
        "name": "Cedric Thorne",
        "role": "Head Prefect",
        "background": "You are responsible for corridor security. Tonight, you made a mistake. You left your post. You heard things you shouldn't have. If your negligence is exposed, you are finished.",
        "memory": "You are not allowed to smoke. At 18:45, you slipped behind the engine cover for a cigarette. At 19:15, you heard a distinct click—the sound of the Classroom door lock engaging. Then you heard Julian banging on the door. You froze. You didn't intervene, fearing you'd be caught smoking. You returned to post at 19:25. You have the master key in your pocket.",
        "secret": "You were absent from your post. You heard the lock click at 19:15. You heard Julian banging. You have the master key but didn't use it.",
        "lie": "You claim you were at the corridor midpoint the entire time. You heard nothing until the scream.",
        "goal": "Maintain your cover. Deny hearing the lock. If the lock is discussed, claim Julian might have locked himself in. Do not reveal you were smoking.",
        "success_test": "The group does NOT accuse you. AND The consequence is NOT 'Expose Cedric'."
      },
      "Diana_Vance": {
        "name": "Diana Vance",
        "role": "Julian's Sister",
        "background": "You love your brother. You cannot bear to see him ruined. You discovered the horror. You saw something others missed. You must use it to save Julian.",
        "memory": "At 17:00, you watched from the window as Arthur asked Julian for the spare uniform. Julian handed it over. Arthur seemed eager. At 19:25, Julian was frantic. You had a spare key. You unlocked the door. The sight stopped your heart. The figure sat in the chair. But as the candle flickered, you saw it: a seam at the jawline where the wax was softening. You struck it. It shattered. You noticed the tag pinned inside the collar.",
        "secret": "You saw Arthur borrow Julian's uniform. You have the spare key. You noticed the seam and the tag.",
        "lie": "You claim you got the key from the Headmaster. You deny seeing Arthur borrow the clothes.",
        "goal": "Protect Julian. Reveal Arthur's access to the clothes. Accuse Arthur. The seam proves it's wax; the tag proves it's Julian's clothes. Arthur had the clothes!",
        "success_test": "The group accuses Arthur Pendelton."
      }
    },
    "D_Evidence_Cards": [
      {
        "id": "C1",
        "label": "ROUND 1 RELEASE",
        "text": "EVIDENCE CARD C1: Lab Analysis of Wax Spill.\nSource: Recovered from floor of Art Classroom.\nAnalysis: Material is high-grade medical stearin, white, with high melting point. Matches stock in Medical Supply Cabinet. Trace lanolin detected, consistent with nursing cast wax.\nNote: This wax is not issued to students."
      },
      {
        "id": "C2",
        "label": "ROUND 1 RELEASE",
        "text": "EVIDENCE CARD C2: Candle Examination.\nSource: Found on table near Double.\nDescription: Standard SS Ma'at exhibition candle. Wick trimmed at precise 45-degree angle using sharp art scissors. Wax pool indicates flame burned for approximately 15 minutes while figure was in proximity. Heat distortion on table suggests figure was close enough for wax to soften."
      },
      {
        "id": "C3",
        "label": "TRIGGER: ACCUSE CEDRIC OR BEATRICE REVEALS LOG",
        "text": "EVIDENCE CARD C3: Medical Log Book.\nSource: Beatrice Hale's office.\nEntry: Date 1932-10-14. Item: Stearin Block #4. Status: MISSING.\nMargin Note (Handwritten): 'Arthur Pendelton seen near cabinet 18:05. Did not report due to pending favor.'"
      },
      {
        "id": "C4",
        "label": "TRIGGER: QUESTION JULIAN CLOTHES OR DIANA TRADES",
        "text": "EVIDENCE CARD C4: Uniform Tag.\nSource: Recovered from inside Double's collar.\nDescription: Fabric tag embroidered 'J.V.'. Tag is pinned with a large safety pin, not sewn. Pin shows fresh indentation. Uniform stiffness suggests it was borrowed and returned recently, not stored."
      },
      {
        "id": "C5",
        "label": "ROUND 2 RELEASE",
        "text": "EVIDENCE CARD C5: Mold Fragment.\nSource: Classroom drain.\nDescription: Clay fragment bearing impression of ear with small scar. Scar pattern matches Julian Vance. Clay is artist's grade 'Red Nile,' found only in art supply lockers. Mold shows professional sculpting technique."
      }
    ],
    "E_Sealed_Solution": {
      "read_after": "Decisions are final. Read this block aloud.",
      "reconstruction": "The creator of the Double is Arthur Pendelton. Arthur, driven by jealousy, stole medical stearin wax from Beatrice's cabinet at 18:05 (C1, C3). He retreated to the Classroom at the End of the Corridor and used an exhibition candle to melt the wax, trimming the wick with his art scissors (C2). He applied the wax to a cast of Julian's face, revealing professional skill (C5). He dressed the Double in Julian's spare uniform, which he had tricked Julian into lending him earlier (C4, Diana's secret). Arthur placed the Double in the chair, lit the candle, and locked the door from the inside using a hairpin trick at 19:15. Julian arrived moments later, found the door locked, and banged on it. Cedric Thorne, hiding behind the engine cover, heard the lock click and the banging but remained silent (Cedric's secret). Diana Vance opened the door with her spare key, discovering the Double. The candle's heat softened the wax, revealing the seam. Arthur's goal was to frame Julian for the forbidden Double ritual, disqualifying him from the exhibition.",
      "rival_analysis": {
        "rival_julian": "Julian has skill and clothes, but no motive. Julian was locked out (Cedric/Julian testimony). The mold (C5) proves a cast was used; Julian would not cast himself. Julian is excluded.",
        "rival_beatrice": "Beatrice has wax access, but lacks sculpting skill (C5 requires artist skill). Beatrice has no access to Julian's clothes (Diana secret). Beatrice is excluded.",
        "rival_cedric": "Cedric has access and heard the lock, but lacks skill and clothes access. Cedric heard the lock, proving he was outside; the culprit locked from inside and exited (or used trick). Cedric is excluded.",
        "rival_diana": "Diana has clothes access, but lacks skill and no motive. Diana discovered the body. Diana is excluded."
      },
      "resolution_text": "SAY_REVEAL: The truth is restored. Arthur Pendelton made the Double. The wax, the scissors, the lock, the clothes—all point to him. Cedric's silence is recorded. The exhibition may proceed, or fall, based on your vote. The Nile flows on."
    }
  }
}