{
  "game_artifact": {
    "A_public_overview": {
      "title": "The Wax and the Wicket",
      "themes": ["The Classroom at the End of the Corridor", "Candle", "Double"],
      "players": "6 Players + 1 DM",
      "setting": "A former boarding school during its final alumni dinner before demolition",
      "tone": "Brittle reunion comedy, with immaculate manners, pointed toasts and the sting of public embarrassment",
      "background": "The Grand Hall of Blackwood Academy groans under the weight of crystal, cut glass, and thirty years of repressed ambition. Tomorrow, wrecking balls arrive. Tonight, the Alumni Association presents the 'Prank of the Century' award, funded by the demolition proceeds and judged by the surviving faculty. The nominees are the Class of '98. The deed occurred in 1998. The award is for a single individual. The Headmaster's portrait watches with painted indifference.",
      "incident": "The toasts are proceeding with lethal politeness. Two guests rise simultaneously to claim the award for the 'Headmaster's Wax Double' incident in the Classroom at the End of the Corridor. Both demand the solo trophy. The faculty chair demands the table reconstruct the deed to determine the sole recipient before the clock strikes midnight and the demolition crews breach the gates.",
      "public_cast": [
        "Arthur Pendelton: Head Boy, Art prodigy, currently a celebrated sculptor. Calm, precise, slightly stiff.",
        "Barnaby Finch: The 'Lookalike', class clown, currently a failed actor. Flamboyant, twitchy, desperate.",
        "Clara Vane: Prefect, keeper of secrets, currently a lawyer. Sharp, protective, unreadable.",
        "David Croft: Science Rep, hoarder of receipts, currently a forensic accountant. Pedantic, literal.",
        "Eleanor Price: Librarian's Assistant, master of schedules, currently an archivist. Quiet, observant.",
        "Felix Thorne: Sponsor, outsider, currently the demolition contractor. Charming, opportunistic."
      ],
      "question": "Who performed the prank that created the Headmaster's Wax Double in the Classroom at the End of the Corridor?",
      "decision": "The group must vote on the recipient of the Solo Award: Arthur, Barnaby, or declare the deed impossible for one person and void the award. The outcome determines who walks away with the trophy, the cash prize, and the immortalised glory—or the public exposure of a stolen honour.",
      "opening": "Ladies and Gentlemen of the Class of '98, pass the mints and check your blazers. We are gathered in the belly of the beast before it is gutted. The demolition crews wait at the gates. Your task is simple, yet your smiles suggest otherwise. Two of you have claimed credit for the prank that broke the Headmaster's composure: the Wax Double found sitting in his chair in the Classroom at the End of the Corridor. The award is for one name. You have the timeline, the evidence, and each other. Reconstruct the night. Determine the truth. And please, for the love of God, do not spill wine on the demolition contracts. The DM will guide you. The clock is ticking. Begin."
    },
    "B_dm_guide": {
      "backstory_and_truth": {
        "truth_summary": "The prank required two people. Arthur Pendelton sculpted the wax figure using a rare 'Blue Seal Candle' from the Science Lab. Barnaby Finch served as the 'Double', swapping blazers with Arthur to cover his absence. The Classroom at the End of the Corridor is too far to allow a round trip in time for the Mandatory Assembly. Arthur set the figure, hid in the room, and was caught by the Headmaster, taking the detention. Barnaby waited in the Assembly wearing Arthur's blazer. Barnaby later took public credit. Arthur claims solo authorship to restore his honour; Barnaby claims solo authorship to protect his status. The truth is a Duo Prank. The blazer swap is the 'Double'. The candle wax on Arthur's shirt proves the sculptor. The corridor distance proves the necessity of the swap.",
        "theme_functions": {
          "Classroom at the End of the Corridor": "Creates the timing constraint. The distance makes a round trip impossible before Assembly. Forces the need for two people (Swap). Without this location, a solo prank is possible, breaking the deduction.",
          "Candle": "Provides the material evidence. The rare Blue Seal Candle leaves distinctive wax residue. Proves Arthur handled the material. Without the candle, the sculptor cannot be identified, breaking the attribution.",
          "Double": "Defines the method and conflict. The 'Double' is the blazer swap impersonation. It explains how Arthur could be caught while 'Barnaby' was seen in assembly. Without the Double, the swap is unexplained, and the solo lies might hold."
        }
      },
      "fact_timeline": [
        {
          "id": "F1",
          "time": "1998, 19:30",
          "place": "Science Lab",
          "action": "Arthur borrows Blue Seal Candle from David. David notes Arthur's signature.",
          "observers": "David Croft"
        },
        {
          "id": "F2",
          "time": "1998, 19:45",
          "place": "Corridor Junction",
          "action": "Arthur hands his blazer to Barnaby. Barnaby puts it on. Arthur in shirt sleeves heads to Classroom. Barnaby heads to Hall.",
          "observers": "Clara Vane (Saw the exchange)"
        },
        {
          "id": "F3",
          "time": "1998, 19:50",
          "place": "Corridor Bell",
          "action": "Quiet Bell rings. Mandatory Assembly starts at 20:00. Headmaster inspects Classroom at 19:55.",
          "observers": "Eleanor Price (Bell Log)"
        },
        {
          "id": "F4",
          "time": "1998, 19:52",
          "place": "Classroom at End of Corridor",
          "action": "Arthur melts Candle, sculpts Wax Double of Headmaster in jester cap. Wax splatters Arthur's shirt. Arthur hides behind desk.",
          "observers": "None"
        },
        {
          "id": "F5",
          "time": "1998, 19:55",
          "place": "Classroom at End of Corridor",
          "action": "Headmaster enters. Sees Wax Double. Turns, finds Arthur hiding. Arthur is caught. Detention assigned.",
          "observers": "Headmaster (Memo C5)"
        },
        {
          "id": "F6",
          "time": "1998, 19:55-20:05",
          "place": "Grand Hall",
          "action": "Barnaby sits in Arthur's seat wearing Arthur's blazer. Blazer has no wax. Barnaby avoids suspicion.",
          "observers": "Assembly Prefects"
        },
        {
          "id": "F7",
          "time": "1998, 20:30",
          "place": "Detention",
          "action": "Arthur returns to blazer. Hides wax stains in shirt cuff. Barnaby claims prank credit publicly to cover Arthur's silence.",
          "observers": "None"
        }
      ],
      "cast_knowledge_map": [
        {
          "role": "Arthur",
          "known": "Sculpted figure. Borrowed Candle from David. Swapped blazer with Barnaby. Caught by Headmaster. Barnaby took credit.",
          "lie": "Claims he ran back from Classroom in time. Claims solo authorship.",
          "goal": "Award Arthur. Prove he ran back.",
          "win": "Vote Arthur."
        },
        {
          "role": "Barnaby",
          "known": "Wore Arthur's blazer. Arthur sculpted. Arthur caught. Barnaby took credit.",
          "lie": "Claims he sculpted it. Claims Arthur helped but he is the author.",
          "goal": "Award Barnaby. Prove he sculpted.",
          "win": "Vote Barnaby."
        },
        {
          "role": "Clara",
          "known": "Saw blazer swap. Knows it was a duo. Protected Arthur by silence.",
          "lie": "Claims she saw nothing suspicious in corridor.",
          "goal": "Expose Duo. Restore truth. Win 'Honourable Truth'.",
          "win": "Vote Void/Duo revealed."
        },
        {
          "role": "David",
          "known": "Lent Candle to Arthur. Knows wax properties.",
          "lie": "None. Objective.",
          "goal": "Identify sculptor via wax.",
          "win": "Truth established (Arthur sculpted)."
        },
        {
          "role": "Eleanor",
          "known": "Bell times. Corridor distance calculation.",
          "lie": "None. Objective.",
          "goal": "Prove timing impossibility.",
          "win": "Timing impossibility proven."
        },
        {
          "role": "Felix",
          "known": "Has lost 'Duo Prize' certificate. Wants to award both.",
          "lie": "Claims he only cares about Solo winner for funding.",
          "goal": "Reveal Duo to award Duo Prize.",
          "win": "Vote Void/Duo revealed."
        }
      ],
      "evidence_register": [
        {
          "id": "C1",
          "title": "Science Lab Request Log",
          "release": "Round 1, All",
          "content": "Shows Arthur borrowed 'Blue Seal Candle'. David's note: 'Arthur Pendelton. High wax content.'"
        },
        {
          "id": "C2",
          "title": "School Schematic",
          "release": "Round 1, All",
          "content": "Map showing Classroom at End of Corridor. Notes: 'Distance from Hall: 250 yards. Walking time: 8 mins one way.'"
        },
        {
          "id": "C3",
          "title": "Bell Schedule",
          "release": "Round 1, All",
          "content": "Quiet Bell 19:50. Assembly 20:00. Headmaster Inspection 19:55."
        },
        {
          "id": "C4",
          "title": "Headmaster's Memo",
          "release": "Round 2, All",
          "content": "'Detention for A. Pendelton. Found hiding in Classroom with prank materials. One student responsible.'"
        },
        {
          "id": "C5",
          "title": "Prefect's Diary Fragment",
          "release": "Round 2, To Clara only (Public if Clara discloses)",
          "content": "'19:45 Junction. Pendelton handed blazer to Finch. Finch wore it. Pendelton in shirt. I said nothing. Pendelton owes me.'"
        },
        {
          "id": "C6",
          "title": "The Lost Duo Prize",
          "release": "Round 2, To Felix only (Public if Felix discloses)",
          "content": "Certificate: 'The Blackwood Duo Prize. For pranks requiring two hands. Discontinued 1990. Valid if deed proven.'"
        }
      ],
      "dm_script": {
        "setup": [
          "SAY-01: Welcome to Blackwood. The wrecking balls wait. The award is for one name. You have three rounds. Round 1: Review public evidence. Discuss. No accusations yet. Round 2: Private evidence releases. You may trade, but words are cheap. Round 3: Final defence and vote. The clock strikes when I say so. Distribute booklets now.",
          "SAY-02: ROUND 1 START. Hand out Cards C1, C2, C3 to all. You have ten minutes to review the timeline and location. The Classroom is at the end of the corridor. The Candle is rare. Discuss."
        ],
        "running": [
          "SAY-03: ROUND 2 START. Hand out Card C4 to all. Hand out Card C5 to Clara. Hand out Card C6 to Felix. Private cards remain private unless their owners share them. You may ask questions, but you must answer truthfully unless your booklet permits a lie. Ten minutes.",
          "SAY-04: ROUND 3 START. All evidence on the table. Each player has two minutes of final defence. Then we vote. The vote is secret ballot. Options: Arthur, Barnaby, Void. If Void, you must state the true sequence. If you vote for a solo candidate who is proven impossible, the award is cancelled and everyone wins nothing but shame."
        ],
        "rulings": [
          "SAY-05: VOTE TALLIED. [DM checks votes]. If majority for Arthur: Arthur wins. Read Ending A. If majority for Barnaby: Barnaby wins. Read Ending B. If majority Void with correct Duo explanation: Duo wins. Read Ending C. If majority Void with wrong explanation: Award Voided. Read Ending D. If tie: Reveal truth and void award. Read Ending D."
        ],
        "lock_decisions": {
          "scoring": {
            "Arthur wins": "Vote Arthur. Arthur gets trophy. Barnaby loses face. P3/P4/P5/Fail. Felix fails.",
            "Barnaby wins": "Vote Barnaby. Barnaby gets trophy. Arthur loses face. P3/P4/P5/Fail. Felix fails.",
            "Duo wins": "Vote Void + Explanation: Arthur sculpted, Barnaby swapped, Timing forced Duo. P3/P4/P5/Felix win. Arthur/Barnaby lose solo award but gain 'Duo Prize' and respect."
          },
          "equivalents": "Void vote must mention 'Two people' or 'Swap' or 'Impossible solo'. Vague void fails. Arthur/Barnaby vote requires no fatal contradiction in evidence presented. If P5 proves timing and vote is Arthur, the DM rules Arthur's lie exposed and award voids automatically unless P1 overcomes evidence (impossible).",
          "success_conditions": [
            "Arthur: Awarded Arthur.",
            "Barnaby: Awarded Barnaby.",
            "Clara: Truth revealed (Void/Duo).",
            "David: Truth revealed.",
            "Eleanor: Truth revealed.",
            "Felix: Truth revealed and Duo Prize mentioned."
          ]
        }
      },
      "endings": {
        "A": "The award goes to Arthur. The table accepts his tale of speed. Barnaby slumps. The trophy is placed on Arthur's chest. As the photographers flash, a piece of blue wax melts from Arthur's cuff and hits the floor. The silence is polite but lethal.",
        "B": "The award goes to Barnaby. Arthur offers a stiff toast. Barnaby accepts with tears. As he lifts the glass, Arthur's blazer (now returned) sits on the table, stained with blue wax on the cuff. Barnaby's face drains of colour. The applause is confused.",
        "C": "The truth stands. The Duo is revealed. Felix produces the Duo Prize. Both stand. The embarrassment is mutual, shared, and redeemed. The demolition crews pause to applaud the perfect symmetry. The award is shared, and the story is corrected.",
        "D": "The award is voided. The contradictions are fatal. The table cannot agree, or chooses wrong. The trophy is locked away. The wrecking balls breach the gates. The prank dies with the school. A bitter silence follows the toast."
      }
    },
    "C_private_booklets": {
      "Arthur": {
        "name": "Arthur Pendelton",
        "text": "You are the architect. You sculpted the Wax Double. You know the mechanics. But tonight, the truth is a double-edged sword. You took the detention. You took the shame. And then Barnaby stole the glory, claiming he did it all. You will not let him win again. You must prove you did the prank. You claim you ran back from the Classroom in time for Assembly. It was a close call, but you made it. You never swapped places. Barnaby is a liar who wanted the credit. Secret: You did swap blazers with Barnaby. You were caught hiding. You kept silent to protect the class dynamic, but you will not sacrifice your honour. Lie: You can truthfully claim you ran back. You can deny the swap. Objective: Get the vote for Arthur. Trade: You know the sculpture details. You can convince people you are the artist. First question: Ask David about the Candle. Win if: The award is given to Arthur."
      },
      "Barnaby": {
        "name": "Barnaby Finch",
        "text": "You are the face. You wore the blazer. You sat in the hall while Arthur hid. You took the credit because Arthur was too proud to claim a prank that got him detention. You are a star, or you were. Now Arthur wants it back. You will not let him. You claim you sculpted the figure yourself. Arthur just 'helped a bit'. You are the author. Secret: You know Arthur sculpted. You know the swap. You took the credit to save Arthur's career, or so you say. But you need this award. Lie: You can claim you sculpted it. You can deny the swap was a cover-up; claim it was just borrowing a jacket. Objective: Get the vote for Barnaby. Trade: You have the Assembly records showing 'Arthur' was present. You can prove your presence. First question: Ask Clara about what she saw. Win if: The award is given to Barnaby."
      },
      "Clara": {
        "name": "Clara Vane",
        "text": "You are the Prefect. You saw everything. At 19:45, you saw Arthur hand his blazer to Barnaby. You saw the swap. You know it was a duo. You kept silent because Arthur owed you a favour that saved your father. Now the favour is called in. Arthur wants you to stay quiet. But the award demands truth. If you speak, you betray Arthur but save the integrity of the night. If you stay silent, the award is stolen. Secret: You have the Prefect's Diary entry describing the swap. You can release it. Lie: You can claim you saw nothing. Objective: Ensure the truth is known. Expose the Duo. Win if: The award is voided or the Duo is revealed."
      },
      "David": {
        "name": "David Croft",
        "text": "You are the Science Rep. Facts are your religion. You lent the Blue Seal Candle to Arthur. Only Arthur signed the log. The wax is distinctive. If anyone sculpted the figure, their hands or clothes would bear the blue residue. You noticed Arthur's shirt had a blue splatter the next day, hidden in the cuff. You noticed Barnaby's blazer was pristine. You do not care about their friendship. You care about the wax. Secret: You know Arthur took the Candle. You suspect the wax proves the sculptor. Lie: None. You report facts. Objective: Identify the true sculptor. Win if: The truth is established (Arthur sculpted, Barnaby did not)."
      },
      "Eleanor": {
        "name": "Eleanor Price",
        "text": "You are the Archivist. Time is your domain. You have the Bell Schedule. You have the Schematic. The Classroom is at the end of the corridor. The distance is 250 yards. Walking time is eight minutes one way. The Headmaster inspects at 19:55. Assembly starts at 20:00. Do the math. If someone sets the figure at 19:50, they cannot return to the hall by 20:00. It is physically impossible for one person to set the prank and be at Assembly. A solo claim is a mathematical lie. Secret: You can calculate the impossibility instantly. Lie: None. You report times. Objective: Prove the timing impossibility. Win if: The timing impossibility is proven and accepted."
      },
      "Felix": {
        "name": "Felix Thorne",
        "text": "You are the Sponsor. You fund the award. You want a winner, but you also love a twist. You found something in the archives: The Blackwood Duo Prize. It was discontinued, but the certificate is valid. If the prank required two people, the Solo award is invalid, but the Duo Prize can be awarded. This saves the night. It turns a bitter fight into a celebration. But the Duo Prize only works if the Duo is proven. You hold the certificate. Secret: You have the Duo Prize Certificate. You want to award both. Lie: You can claim you only care about a Solo winner to pressure the group. Objective: Reveal the Duo and award the Duo Prize. Win if: The Duo is revealed and the Duo Prize is awarded."
      }
    },
    "D_evidence_cards": [
      {
        "id": "C1",
        "title": "Science Lab Request Log",
        "text": "Blackwood Academy Science Department. Date: 14 Oct 1998. Item: Blue Seal Candle (Demonstration Grade). Borrowed by: A. Pendelton. Signature: Arthur Pendelton. Notes by D. Croft: 'High wax content. Adheres to skin and fabric. Difficult to remove. One unit only.'"
      },
      {
        "id": "C2",
        "title": "School Schematic Extract",
        "text": "Blackwood Academy Grounds. Corridor Plan. Annotation: 'Classroom 6B is located at the far eastern terminus of the Grand Corridor. Distance from Grand Hall entrance: 250 yards. Standard walking pace requires approximately 8 minutes one way. Door locks automatically at dusk.'"
      },
      {
        "id": "C3",
        "title": "Bell Schedule and Protocol",
        "text": "Blackwood Academy Daily Protocol. 19:50: Quiet Bell. All students to assembly locations. 19:55: Headmaster Inspection of designated rooms. 20:00: Mandatory Assembly. Late arrivals are detained. Headmaster Memo: 'Inspections are punctual. No exceptions.'"
      },
      {
        "id": "C4",
        "title": "Headmaster's Detention Memo",
        "text": "From: Headmaster Sterling. To: Dean of Discipline. Date: 15 Oct 1998. Subject: Classroom 6B Prank. During inspection, I discovered a crude wax effigy in my chair. Upon turning, I found A. Pendelton hiding behind the desk. He was in possession of the effigy materials. One student was present and responsible. Detention assigned to Pendelton."
      },
      {
        "id": "C5",
        "title": "Prefect's Diary Fragment",
        "text": "Private. C. Vane. 14 Oct 1998, 19:45. Junction. Pendelton and Finch met. Pendelton removed blazer. Handed it to Finch. Finch put it on. Pendelton in shirt sleeves. Finch nodded. Pendelton left toward East. Finch left toward Hall. I watched. I said nothing. Pendelton owes me for the incident in '96. This is the repayment."
      },
      {
        "id": "C6",
        "title": "The Lost Duo Prize",
        "text": "Blackwood Academy Alumni Association. Certificate of Merit. The Blackwood Duo Prize. Awarded annually to a pair of students for a prank requiring two distinct actions or presences. Discontinued 1990 due to budget cuts. Legal Note: If a deed is proven to require two participants, the Solo Award is superseded by this certificate, and both recipients are honoured."
      }
    ],
    "E_sealed_solution": {
      "answer": "The prank was performed by Arthur and Barnaby as a duo. Arthur sculpted the wax figure; Barnaby provided the cover via a blazer swap. A solo performance was impossible due to the timing constraint of the Classroom at the End of the Corridor.",
      "reconstruction": "At 19:30, Arthur borrowed the Blue Seal Candle from David (C1). At 19:45, Arthur and Barnaby executed a blazer swap at the Corridor Junction. Arthur, now in shirt sleeves, took the Candle to the Classroom. Barnaby, wearing Arthur's blazer, went to the Hall (C5). Arthur arrived at the Classroom and sculpted the figure, staining his shirt with blue wax (F4). At 19:55, the Headmaster found Arthur hiding (C4). Barnaby was present at Assembly wearing the clean blazer (F6). The distance of 250 yards and 8-minute walk (C2) combined with the 19:55 inspection and 20:00 Assembly (C3) proves no one could set the figure and return to Assembly. The wax proves Arthur sculpted (C1, David's knowledge). The swap proves the Double method (C5). The true sequence requires both.",
      "rival_explanations": {
        "Arthur Solo": "Arthur claims he ran back. Refuted by C2/C3. 8 mins walk + setup time > 5 min window. Impossible.",
        "Barnaby Solo": "Barnaby claims he sculpted. Refuted by C1. Arthur borrowed Candle. David knows wax on Arthur. Barnaby's blazer clean.",
        "Arthur Helped Barnaby": "Refuted by C5. Swap shows Arthur left to do the deed, Barnaby took the cover. Roles reversed."
      },
      "red_herrings": "C4 says 'One student responsible', but this is the Headmaster's observation, not a proof of solo capability. He only saw Arthur. C5 is the key to the swap. The clean blazer on Barnaby disproves Barnaby sculpting.",
      "consequences": "If the group votes Duo/Void with correct explanation, Felix wins with Duo Prize. P3/P4/P5 win. Arthur/Barnaby share honour. If Solo voted, winner takes all but facts remain exposed in solution."
    }
  }
}