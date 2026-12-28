{
  "game": {
    "title": "The Double Toast at St. Jude's",
    "themes": ["The Classroom at the End of the Corridor", "Candle", "Double"],
    "players": 6,
    "dm": 1,
    "setting": "St. Jude's Boarding School, the night before demolition. The Great Hall is a scaffold of memories and plastic cups.",
    "tone": "Brittle reunion comedy. Immaculate manners masking vicious pettiness. Public embarrassment is the currency of war.",
    "incident": "During the final toast, the Headmaster (now retired and senile) insists on presenting the 'Thistlewick Trophy' for the deed of the 'Midnight Double' performed in '08. Two alumni, Al and Bea, stand up simultaneously, each claiming sole credit. The group must decide who receives the trophy. The loser will be forced to recite their most embarrassing school infraction over the hall PA.",
    "question": "Who truly performed the deed of the Midnight Double?",
    "decision": "Cast a secret ballot for the award. If the majority votes correctly, the hero wins the trophy and the villain suffers the PA shaming. If the majority votes incorrectly, the villain wins, the hero is shamed, and a hidden scandal is revealed.",
    "public_cast": [
      "Al Vance: Arrogant, impeccably dressed. Claims he saved the Headmaster.",
      "Bea Thorne: Sharp, defensive. Claims she saved the Headmaster.",
      "Ced Prynne: Nervous, avoids eye contact. The self-proclaimed King of Pranks.",
      "Daph Sterling: Quiet observer, clutching a sketchbook.",
      "Eve Marsh: Science nerd, tinkering with a lighter.",
      "Flix O'Malley: Drama captain, wearing a heavy coat indoors."
    ]
  },
  "dm_guide": {
    "backstory": "In '08, Ced set a 'Flour Bucket' prank on the Classroom at the End of the Corridor, triggered by a melting Candle pin. Thistlewick was scheduled to walk the corridor. Bea discovered the plot. She couldn't disable the trap without exposing Ced, whom she secretly dated. She grabbed the old ceremonial robe (the 'Double') from Flix's props room, donned it, and stood in the doorway. The bucket dumped on the Double. A draft from the corridor blasted the molten Candle wax onto the Double's left cuff. Thistlewick walked past safely. Ced saw a flour-covered figure flee, assumed the prank worked, and never knew Bea saved him. Flix recovered the robe, hid a golden button from it, and stored the rest. Eve, jealous of Ced, swapped the prank's Candle with a faster-burning blue-wax variant, inadvertently accelerating the trap. Al was nowhere near the deed; he simply saw the trophy and decided to steal Bea's thunder.",
    "fact_timeline": [
      {
        "fact": "F1",
        "time": "23:00",
        "place": "Classroom at the End of the Corridor",
        "action": "Ced sets prank. Bucket on doorframe. Candle melts pin at 23:15. Eve swapped Candle for Blue-Wax fast-burn.",
        "observers": "Eve (secret), Ced."
      },
      {
        "fact": "F2",
        "time": "23:10",
        "place": "Drama Room",
        "action": "Bea takes 'Double' robe. Flix hides Golden Button.",
        "observers": "Flix."
      },
      {
        "fact": "F3",
        "time": "23:14",
        "place": "Corridor / Classroom Door",
        "action": "Bea wears Double, stands in doorway. Corridor draft blows wax left.",
        "observers": "Daph (hiding in Classroom, saw silhouette)."
      },
      {
        "fact": "F4",
        "time": "23:15",
        "place": "Classroom Door",
        "action": "Bucket drops. Flour covers Double. Blue wax drips on Left Cuff of Double and Bea's coat.",
        "observers": "Ced (saw flour, didn't see face), Daph."
      },
      {
        "fact": "F5",
        "time": "23:16",
        "place": "Corridor",
        "action": "Thistlewick walks past, safe. Double flees.",
        "observers": "None."
      }
    ],
    "evidence_register": [
      {
        "card": "C1",
        "release": "Start",
        "text": "Award Citation: 'For the Midnight Double, a selfless deception at the Classroom at the End of the Corridor, shielding the Headmaster from the Candle's wrath.'",
        "reliability": "Truth, but vague."
      },
      {
        "card": "C2",
        "release": "Bea voluntary",
        "text": "Bea's Cuff. A patch of blue wax fused to the fabric.",
        "reliability": "Truth. Proves Bea was hit by wax. Must match C3/C4."
      },
      {
        "card": "C3",
        "release": "Flix voluntary",
        "text": "The Double Robe. Flour dusted, heavy blue wax on the left cuff. Missing the Golden Button.",
        "reliability": "Truth. Links Double to Blue Wax. Missing button is Flix's secret."
      },
      {
        "card": "C4",
        "release": "Round 1 (Public)",
        "text": "Candle Stump. Found in trash. White wax, slow-burn wick.",
        "reliability": "Red Herring / Context. Original candle. Prank used Blue. Contradiction proves tampering."
      },
      {
        "card": "C5",
        "release": "Daph voluntary",
        "text": "Daph's Sketch. Silhouette in robe standing in Classroom doorway. Arrow notes 'Draft blows left.'",
        "reliability": "Truth. Proves Double was in doorway. Draft explains wax placement."
      },
      {
        "card": "C6",
        "release": "Ced voluntary",
        "text": "Ced's Note. 'Target hit. Figure fled. No sign of Thistlewick. Did it work?'",
        "reliability": "Truth. Confirms Ced saw flour figure, not Thistlewick."
      },
      {
        "card": "C7",
        "release": "Eve voluntary",
        "text": "Eve's Lab Sheet. 'Swapped Candle in 404. Blue wax, 30% faster melt. Just a tweak.'",
        "reliability": "Truth. Explains Blue Wax source. Exposes Eve."
      }
    ],
    "dm_script": {
      "SAY_01": "Welcome to the final night of St. Jude's. Demolition starts at dawn. We have one last tradition: the Thistlewick Trophy. But we have a problem. Al and Bea both claim the deed of the 'Midnight Double.' You have forty minutes to interrogate, trade secrets, and decide who gets the trophy. The loser reads their shame over the PA. Remember your manners. Or don't. The school is falling anyway.",
      "SAY_02": "Round One. You may speak to anyone. You may show evidence voluntarily. The DM will release C1 and C4 now. If you need more, you must ask or trade. Lying is permitted, but evidence can catch you. The goal is to find the truth and vote.",
      "SAY_03": "Round Two. The clock is melting. You may continue negotiations. If you have the evidence, use it. If you are hiding it, your silence may be your undoing. Five minutes remain.",
      "SAY_04": "Time. Stand up. Cast your secret ballot. Write the name of the person you award the trophy. If you believe neither deserves it, you may abstain, but a deadlock means the DM chooses the winner at random, and both claimants suffer the PA. Silence is not an option for the DM.",
      "SAY_05": "Results. [DM reads outcome]. [DM reads consequence]. Now, the truth is revealed."
    },
    "running_order": "Distribute booklets. Read SAY_01. Release C1, C4. Allow 20 mins discussion. Read SAY_02. Release C4 explicitly if missed. Allow 20 mins. Read SAY_03. Allow 5 mins. Read SAY_04. Collect ballots. Tally. Read SAY_05. Read Solution E. Check win conditions.",
    "win_conditions": {
      "global": "Majority votes for Bea = Truth Path. Majority votes for Al = False Path. Tie = Random (DM picks).",
      "bea": "Truth Path AND Ced's identity as Prankster remains hidden AND Flix's theft of Button remains hidden.",
      "al": "False Path (Award goes to Al) OR Truth Path but Bea is identified as having a secret that triggers PA shame (Bea fails if Ced or Flix exposed? No, Bea wins if award goes to her and her allies safe. Al wins if award goes to Al OR if Bea is shamed via PA. If Truth Path but Ced exposed, Bea is shamed? No. Bea's shame is the PA. If Truth Path, Al gets PA. So Al loses. Al wins if False Path or if Bea gets PA. Bea gets PA only if False Path. So Al wins iff False Path. Bea wins iff Truth Path AND allies safe. If allies exposed, Bea still wins award but allies lose? Bea's test is Award AND Allies. If allies fail, Bea fails. This pressures Bea to protect Ced/Flix.)",
      "ced": "Group never identifies Ced as the Prankster.",
      "daph": "Group never discovers Daph was hiding in the Classroom (requires Daph to not show C5, or trade C5 without revealing location).",
      "eve": "Group never identifies Eve swapped the Candle.",
      "flix": "Group never discovers Flix stole the Golden Button."
    }
  },
  "booklets": [
    {
      "role": "Al Vance",
      "text": "You are Al. You stand for the trophy. Bea Thorne is lying. You may not have been the one in the doorway, but you know Bea's little secrets. You know she was dating the school's worst prankster. You can expose her romance to humiliate her, but that might blow your cover if you seem too familiar with the prank. \n\nYou suspect Flix has something. Flix was always hoarding drama props. If Flix has the robe, Flix might help you for a price. You also know Eve has a temper; she might have tampered with the prank. Use Eve's paranoia.\n\nYour Goal: The trophy goes to Al. OR Bea is forced to read her shame over the PA.\n\nWhat you know: Bea dates Ced. Ced is the prankster. The deed happened in '08. You were at a party that night, but you can claim you rushed over.\n\nStart by cornering Flix. Demand to see what they're hiding in that coat."
    },
    {
      "role": "Bea Thorne",
      "text": "You are Bea. You saved Thistlewick. You stood in the Classroom at the End of the Corridor wearing the Double robe and took the flour bucket so your secret date wouldn't get caught. You have a patch of blue wax on your cuff that proves it. But if you show the wax, people will ask about the robe, and if the robe appears, Flix might slip up about the missing button, which could drag you into drama scandals. Worse, if Ced is exposed as the prankster, the romance is out, and you'll be shamed.\n\nYour Goal: The trophy goes to Bea, AND Ced's prank remains secret, AND Flix's theft remains secret.\n\nWhat you know: You have the wax. You know Al is a fraud. You know Ced is nervous. You know Daph was sketching everywhere.\n\nYou must prove you are the hero without exposing your allies. You need to find evidence of the Double and the Candle wax. Confront Al with his lack of wax. Trade with Daph carefully; you need the sketch, but you can't let them know why you need it."
    },
    {
      "role": "Ced Prynne",
      "text": "You are Ced. You set the Flour Bucket prank in '08. You thought it hit Thistlewick. You didn't know someone took the hit. Now you see the 'Midnight Double' story. You suspect Bea. If you admit you're the prankster, you're doomed. But if the truth comes out, you might be cleared if the group sees you didn't hurt anyone.\n\nYour Goal: No one identifies you as the prankster.\n\nWhat you know: You set the prank. You saw a flour figure flee. You didn't see the face. You have a note about the hit. You know Bea and Al are fighting. You suspect Al is lying because Al was never brave.\n\nYou can show your note to prove the prank happened, but that risks revealing you. You need to deflect blame. Suggest Eve tampered with the setup. Push for Al to win; Al won't dig into the prank details as hard as Bea would."
    },
    {
      "role": "Daph Sterling",
      "text": "You are Daph. You claim you were in the library in '08. You weren't. You were hiding in the Classroom at the End of the Corridor, stealing a letter from Thistlewick's desk. You saw the whole thing. You saw a silhouette in a robe, the bucket, and the draft blowing left. You sketched it all.\n\nYour Goal: No one discovers you were in the Classroom stealing the letter.\n\nWhat you know: You have the sketch showing the Double and the draft. You know someone took the hit. You suspect Bea. You also saw Flix near the drama room.\n\nThe sketch is powerful. If you show it, you prove who was in the doorway, but you might reveal you were watching from the Classroom. You can claim you saw this through the window from the corridor, but the draft arrow gives you away if pressed. Trade the sketch for protection."
    },
    {
      "role": "Eve Marsh",
      "text": "You are Eve. You're the science whiz. In '08, you hated how Ced treated Bea. You swapped the prank's candle with a blue-wax, fast-burn variant to ensure the trap triggered faster, hoping to scare Ced straight. It worked too well; someone took the hit.\n\nYour Goal: No one discovers you swapped the Candle.\n\nWhat you know: You have the lab sheet. You know the wax should be blue. The stump found now might be white. That discrepancy is dangerous. You can use the blue wax fact to prove the hero, but that links to you. Or you can stay silent and let the white stump confuse everyone.\n\nIf Bea wins, she might be too grateful to investigate. If Al wins, he's a jerk but won't care about candles. Help Bea if she offers you immunity, or let Al win to hide your tampering."
    },
    {
      "role": "Flix O'Malley",
      "text": "You are Flix. You have the Double robe in your coat. You recovered it in '08. You also stole the Golden Button from the cuff and keep it in your pocket. The robe has flour and blue wax on the left cuff. You know the truth: the robe proves who took the hit. But if you show the robe, people will notice the missing button. You'll be branded a thief.\n\nYour Goal: No one discovers you stole the Golden Button.\n\nWhat you know: You have the robe. You know Bea used it. You know Al is lying. You can trade the robe to Bea for a favor, or to Al for a bribe. If you reveal the robe, you must explain the missing button. Maybe blame the prank? Or claim you lost it?\n\nThe robe is the key to the game. Use it to negotiate your safety. If you expose the button theft, you lose everything. Keep the robe hidden until you have a deal."
    }
  ],
  "evidence_cards": [
    {
      "id": "C1",
      "text": "THE THISTLEWICK CITATION\n'For the Midnight Double, a selfless deception performed at The Classroom at the End of the Corridor, where one brave soul stood as a shield against the Candle's wrath, preserving the dignity of our Headmaster.'\n\nRecipient: [Redacted]"
    },
    {
      "id": "C2",
      "text": "BEA'S CUFF\nA close-up photo of a coat cuff. A distinct patch of hardened blue wax is fused to the fabric. The wax is lumpy, indicating it was molten when it struck."
    },
    {
      "id": "C3",
      "text": "THE DOUBLE ROBE\nThe heavy ceremonial robe. It is dusted with white flour. On the left cuff, a large streak of blue wax is visible. The right cuff is pristine. A hole where the Golden Button should be is obvious; the threads are torn."
    },
    {
      "id": "C4",
      "text": "CANDLE STUMP\nRemains of a candle found in the demolition rubble. White wax, standard slow-burn wick. No blue residue."
    },
    {
      "id": "C5",
      "text": "DAPH'S SKETCH\nCharcoal drawing. A figure in a bulky robe stands in a doorway. An arrow points to the left shoulder with the note: 'Corridor draft at the End blows hard left. Wax patterns confirm.' The background shows the distinctive arch of the Classroom window."
    },
    {
      "id": "C6",
      "text": "CED'S NOTE\nScrawled on a napkin: '23:15. Trigger set. Boom. Flour everywhere. Figure runs. No Thistlewick. Did I miss? Or did he dodge? Prank King reigns.' Signed 'C'."
    },
    {
      "id": "C7",
      "text": "EVE'S LAB SHEET\n'Experiment 404. Swapped standard candle with Blue-Wax composite. Melt rate +30%. Objective: Accelerate timing. Risk: Wax discoloration. Status: Executed.'"
    }
  ],
  "solution": {
    "truth": "Bea Thorne is the hero. She wore the Double robe in the Classroom doorway. The bucket dumped flour and blue candle wax on her. The draft from the corridor blasted the wax onto the left cuff. Ced's prank was real, but Bea took the hit. Flix has the robe, proving the left-cuff wax and the missing button. Eve swapped the candle, explaining the blue wax against the white stump. Daph's sketch confirms the draft and location. Al has no evidence and is a fraud.",
    "rival": "Al claims he saved the Headmaster. He has no wax, no witness, and no link to the Double. He relies on social pressure and attacking Bea's character. If players fall for this, they vote Al. The white stump (C4) can mislead players into thinking blue wax is fake, but C7 and C3 reconcile the blue wax as the true prank wax.",
    "mechanism": "The deduction chain: C4 (White Stump) suggests the prank used white wax. C2 (Bea's Blue Wax) seems to mismatch. C7 (Eve's Sheet) reveals Eve swapped the candle for blue wax. C3 (Robe) shows blue wax on the left cuff, matching C2 and C7. C5 (Sketch) confirms the left-cuff pattern via the corridor draft at the Classroom. C6 (Note) confirms the prank timing and flour. Conclusion: Bea wore the robe, took the blue wax hit, and saved Thistlewick.",
    "consequences": "If Truth Path: Bea wins trophy. Al reads shame. Check private wins. If False Path: Al wins trophy. Bea reads shame. Check private wins. If Tie: DM picks random. Both read shame."
  }
}