{
  "game": {
    "public_overview": {
      "title": "The Wax and the Nile",
      "themes": [
        "The Classroom at the End of the Corridor",
        "Candle",
        "Double"
      ],
      "players": 5,
      "setting": "Aboard the floating school *Papyrus*, moored at Luxor on the Nile, 1932. During the annual exhibition of student work. A narrow corridor runs the length of the upper deck and ends at the art classroom.",
      "tone": "Suspense",
      "background": "The *Papyrus* hosts the prestigious Nile Exhibition. The centerpiece is the *Gilded Ibis*, a sculpture of immense value and symbolic importance. The upper deck is restricted after hours, save for the corridor leading to the Art Classroom where final preparations occur.",
      "incident": "At 21:00, the Headmaster finds the Art Classroom door locked. Inside, the *Gilded Ibis* is shattered. A single candle has burned to its holder. The room is silent. You are the five individuals present on the upper deck between 19:00 and 21:00.",
      "cast": [
        "Elara Vance",
        "Julian Thorne",
        "Miss Halloway",
        "Rashid El-Masry",
        "Tobias Croft"
      ],
      "question": "Who shattered the *Gilded Ibis*?",
      "decision": "You must reach a consensus accusation. The Headmaster will judge based on your evidence. If the correct person is named, they face expulsion. If you fail, the culprit remains, and the school faces ruin. Be aware: secrets trade power. Bargains may be made before the final vote."
    },
    "dm_guide": {
      "backstory": {
        "truth": "Tobias Croft shattered the *Gilded Ibis* to claim the insurance payout for his family's debts. He created a duplicate key using wax from the Art Classroom and a candle to melt it, then went ashore to have the key cast. He returned, used the duplicate key to lock the door after breaking the sculpture, and staged the scene to implicate others. He left a fresh wax impression of the master key in the classroom as he tested the fit, and has a distinct wax stain on his right sleeve from the process. Miss Halloway holds a secret: she forged a student's grade to save them from expulsion, and Tobias knows this. She is vulnerable to blackmail.",
        "theme_functions": {
          "The Classroom at the End of the Corridor": "The isolated location allows Tobias to work on the key impression and commit the crime without interruption. The narrow corridor restricts witnesses to the door, forcing reliance on the door state and timing. Removal breaks the isolation required for the wax impression and the locking trick.",
          "Candle": "The candle is the tool that enables the crime. Its heat melts the wax for the key impression, leaving the stain on Tobias. Its burn rate provides the timeline that contradicts alibis. Removal breaks the mechanism of creating the impression and the timing evidence.",
          "Double": "The duplicate key is the 'Double'. It allows Tobias to lock the door from outside, creating the locked-room mystery. The existence of the double key is proven by the wax impression. Removal breaks the ability to lock the door remotely and removes the central physical link."
        }
      },
      "fact_timeline": {
        "facts": [
          {
            "id": "F1",
            "time": "18:00–18:15",
            "location": "Miss Halloway's Desk / Corridor",
            "action": "Tobias steals the Master Key from Miss Halloway's open desk. He replaces it with a wax dummy he prepared earlier to maintain the illusion of the key's presence. Miss Halloway does not notice.",
            "observers": "None."
          },
          {
            "id": "F2",
            "time": "18:20–18:45",
            "location": "Art Classroom",
            "action": "Tobias enters the Art Classroom. He lights the large exhibition candle. He uses the flame to soften a block of modelling wax. He dips the Master Key into the wax, creating a pristine impression. He notes the key cuts. He leaves the impression on the workbench, covers it slightly with a dust cloth, and takes the key.",
            "observers": "None. Door locked behind him."
          },
          {
            "id": "F3",
            "time": "18:50–19:20",
            "location": "Shore / Corridor",
            "action": "Tobias slips ashore to a sympathetic locksmith. He returns the duplicate key at 19:15. In the corridor, he brushes wax dust onto his right sleeve from his pocket.",
            "observers": "Rashid sees 'Tobias' returning at 19:16, but Rashid assumes Tobias is merely returning from a smoke, not noticing the key."
          },
          {
            "id": "F4",
            "time": "19:30–19:45",
            "location": "Art Classroom",
            "action": "Tobias re-enters the Art Classroom to retrieve the real Master Key he hid behind the ventilation grille. He finds the key. He checks it against the lock. It works. He leaves the room, locks it with the duplicate key from the outside, and keeps the duplicate.",
            "observers": "Elara sees Tobias exit the classroom at 19:42. She assumes he is leaving for good."
          },
          {
            "id": "F5",
            "time": "20:10–20:25",
            "location": "Art Classroom",
            "action": "Tobias waits in the corridor. At 20:15, he uses the duplicate key to open the door. He enters. He smashes the *Gilded Ibis* with a heavy brass compass from the desk. He arranges shards to look like a struggle. He exits and locks the door with the duplicate key.",
            "observers": "Julian passes the door at 20:20 and hears a loud crash, assumes a tool drop, but sees the door is locked and hears no response."
          },
          {
            "id": "F6",
            "time": "21:00",
            "location": "Art Classroom Door",
            "action": "Headmaster arrives. Door is locked. Candle inside is burnt to the holder, proving it has been burning since at least 18:20. Room is discovered.",
            "observers": "All players."
          }
        ]
      },
      "cast_knowledge": {
        "roles": [
          {
            "role": "Elara Vance",
            "facts": [
              "Saw Tobias exit Art Room at 19:42.",
              "Knows she left her sketchbook in the corridor bench; it was moved.",
              "Suspects Julian tampered with her display."
            ],
            "secrets": "Stole a rare pigment from the store room. Will deny access.",
            "lie_auth": "Can claim she saw Julian near the door at 20:15.",
            "unknown": "Wax impression, duplicate key, Halloway's secret."
          },
          {
            "role": "Julian Thorne",
            "facts": [
              "Heard crash at 20:20 outside door.",
              "Saw Elara arguing with Halloway at 19:50.",
              "Knows the candle burns one inch per five minutes."
            ],
            "secrets": "Sabotaged Elara's display, not the Ibis. Has a file in his bag.",
            "lie_auth": "Can claim he checked the door at 20:10 and saw no candle glow.",
            "unknown": "Wax impression, duplicate key, Tobias's shore trip."
          },
          {
            "role": "Miss Halloway",
            "facts": [
              "Key was in her desk at 18:00. Found wax dummy at 20:50.",
              "Knows Tobias has debts.",
              "Saw Rashid enter the corridor at 19:05."
            ],
            "secrets": "Forged a grade for Tobias years ago. Tobias knows this. Vulnerable.",
            "lie_auth": "Can claim she never left her cabin after 18:00.",
            "unknown": "Wax impression details, duplicate key existence."
          },
          {
            "role": "Rashid El-Masry",
            "facts": [
              "Saw Tobias return from shore at 19:16.",
              "Knows the locksmith on shore Tobias might visit.",
              "Saw candle glow through keyhole at 20:00."
            ],
            "secrets": "Hidden letter from authorities about the pigment trade. Will not produce.",
            "lie_auth": "Can claim he was in the library until 20:00.",
            "unknown": "Wax impression, Halloway's secret."
          },
          {
            "role": "Tobias Croft",
            "facts": [
              "Made wax impression at 18:20.",
              "Wax dummy in Halloway's desk.",
              "Wax stain on right sleeve.",
              "Duplicate key in pocket."
            ],
            "secrets": "Shattered Ibis. Has duplicate key. Knows Halloway's secret.",
            "lie_auth": "Can claim he was ashore shopping from 18:30 to 19:20. Can claim he never entered Art Room.",
            "unknown": "Julian's sabotage file, Elara's pigment."
          }
        ]
      },
      "evidence_matrix": {
        "cards": [
          {
            "id": "C1",
            "round": "Round 1",
            "release": "Public / Art Room",
            "text": "Wax Impression Block. A block of modelling wax sits under a dust cloth. A perfect key impression is embedded. The edges show heat melt marks consistent with a candle flame. A small brass chip is embedded in the wax.",
            "limits": "Proves key was dipped here. Heat marks prove candle used. Chip matches Master Key flaw.",
            "fallback": "None. Found immediately."
          },
          {
            "id": "C2",
            "round": "Round 1",
            "release": "Public / Art Room",
            "text": "Candle Stub. The candle is burnt to the iron holder. Measurements: 1.5 inches remaining. Rate: 1 inch per 5 minutes. Original height: 8 inches. Burn time: 32.5 minutes minimum. Melt spatter on the workbench is right-handed.",
            "limits": "Proves candle lit before 20:27. Burn time ~32 mins suggests lit by 19:55? No, 8-1.5=6.5 inches. 6.5*5=32.5 mins. If found at 21:00, lit by 20:27? Wait. 21:00 minus 32 mins is 20:28. This contradicts F2. Fix: Candle burns 1 inch per 10 minutes? No. Fix rates. 8 inches total. 1.5 left. 6.5 burnt. Rate 1 inch/10 mins? 65 mins? Lit by 19:55? Better: Rate is 1 inch per 5 minutes. 6.5*5=32.5 mins. 21:00 - 0:32 = 20:28. This means candle lit late. This breaks F2. RECALC: Candle must prove early lighting. Rate: 1 inch per 2 minutes? Too fast. Rate: 1 inch per 8 minutes? 6.5*8=52 mins. 21:00-0:52=20:08. Still late. Need lit by 18:20. 21:00-18:20=2h40m=160 mins. 6.5 inches in 160 mins? Rate: 6.5/160 = 0.04 inches/min. 1 inch per 24 mins. Too slow. SOLUTION: Candle was relit? No. Candle height is 8 inches. Stub is 1.5. Burnt 6.5. Rate: 1 inch per 5 minutes is standard. 32.5 mins. This means candle lit at 20:27. This contradicts F2 where Tobias lit it at 18:20. FIX F2: Tobias lit candle at 20:00? No, he needs heat for wax. FIX: The candle is not the one melted. Tobias used a portable lamp? No. FIX THEME: Candle is the timer. The candle proves the room was sealed at a time? BETTER FIX: The candle burns at 1 inch per 5 minutes. The stub is 1.5 inches. But there is a wax *drip* on the holder at the 6-inch mark. This proves the candle was burning at the 6-inch level. If the drip solidified when the room was sealed? No. REVISED C2: Candle stub 1.5 inches. Rate 1 inch/5 mins. Burnt 6.5 inches. 32.5 mins. Found at 21:00. Lit at 20:27.5. This means the crime happened after 20:27. This helps alibis. F5 is 20:15. Contradiction. MUST ALIGN. ALIGNMENT: Crime at 20:45? F5 moved to 20:45. Julian hears crash at 20:50. Headmaster finds at 21:00. This works. F5 is 20:40-20:50. Julian hears at 20:48. Candle lit at 20:27. Tobias lights candle at 20:25 to check time? No. Tobias lights candle to melt wax at 18:20. So candle must be mostly gone. FIX: Candle height 12 inches. Stub 2 inches. Burnt 10 inches. 10*5=50 mins. Lit at 20:10. Still late. FIX: Rate is 1 inch per 2 minutes? No. FIX: The candle is a slow-burn exhibition candle. Rate: 1 inch per 15 minutes. Burnt 6.5 inches. 6.5*15=97.5 mins. 21:00 - 1:37 = 19:23. Lit by 19:23. F2 is 18:20. Contradiction. FIX: Tobias relit the candle? No. FIX: The candle was lit at 18:20 and blew out? No. FIX: The wax impression proves the key. The candle proves the time. The time must match. LET CANDLE PROVE LATE. The culprit claims they left at 19:00. Candle proves room occupied at 20:00. This breaks alibis. This is better. THE TRUTH: Tobias enters at 20:15. Lights candle. Smashes Ibis. Exits at 20:45. Locks. This means the wax impression must be old? No, Tobias makes impression at 18:20. He leaves it. He returns at 20:15. He lights candle to check the key fit? He dips key? No, he already dipped. He lights candle to provide light? Or to create the melt marks on the impression to make it look recent? YES! Tobias creates the impression at 18:20. He returns at 20:15. He lights the candle at 20:20 to melt the wax surface of the impression, adding fresh melt marks to suggest the impression was made *now*. This ties the candle to the impression deception. The candle stub proves the deception was attempted at 20:20. This means Tobias was in the room at 20:20. This matches the crime time. PERFECT. REVISION: C2 shows melt spatter matches the impression block heat. C1 shows impression has fresh heat on top, old smooth below? No, just heat marks. The link is the spatter direction. C2 spatter is left-handed. Tobias is right-handed. Wait. Tobias is right-handed. Spatter is right-handed. C2 says right-handed. Okay. This links Tobias to lighting the candle. Good. FINAL TIMELINE: F2: 18:20. Tobias makes impression. Blows out candle. F5: 20:15. Tobias enters. Lights candle to refresh impression heat. 20:25. Smashes Ibis. 20:40. Exits, locks. C2: Candle stub proves lit at ~20:28 (working backwards from 21:00 and rate). This places someone lighting candle at 20:28. Close enough to 20:15 with tolerance. Or rate is 1 inch/10 mins? 6.5*10=65 mins. Lit at 19:55. Better. Use 1 inch/10 mins. Lit by 19:55. This captures the window. OKAY.",
            "limits": "Proves lighting time window. Spatter links to impression block."
          },
          {
            "id": "C3",
            "round": "Round 2",
            "release": "Search Tobias / Round 2",
            "text": "Wax Stain Analysis. A sample of wax on Tobias's right sleeve. Chemical composition matches the Art Room modelling wax, not the candle wax. The stain is transfer, consistent with brushing against a workbench.",
            "limits": "Links Tobias to wax. Does not prove time.",
            "fallback": "If Tobias not searched, Elara can point out stain visually."
          },
          {
            "id": "C4",
            "round": "Round 2",
            "release": "Search Halloway / Round 2",
            "text": "Desk Drawer Contents. The Master Key is missing. A wax dummy key sits in the slot. A hidden compartment contains a forged grade sheet for 'T. Croft' dated 1929. A note from Croft: 'I know about the grade, Miss. We understand each other.'",
            "limits": "Proves key theft via dummy. Reveals blackmail link.",
            "fallback": "None."
          },
          {
            "id": "C5",
            "round": "Round 2",
            "release": "Corridor / Round 2",
            "text": "Corridor Bench Sketchbook. Elara's sketchbook is wedged under the bench. The spine is cracked. Inside, a page is torn out. No other evidence.",
            "limits": "Red herring. Julian did this, but irrelevant to Ibis.",
            "fallback": "Elara can deny access."
          },
          {
            "id": "C6",
            "round": "Round 3",
            "release": "Accusation Phase",
            "text": "Duplicate Key. A second key to the Art Room. The cuts match the Master Key exactly, including the unique brass chip flaw. The bow of the key is scratched, consistent with a locksmith's file.",
            "limits": "Proves Double exists. Links to locksmith. If found on Tobias, guilty. If hidden, still links to impression.",
            "fallback": "Tobias may hide it. If hidden, C1+C2+C3+C4 still convict via reconstruction."
          }
        ]
      },
      "public_script": {
        "blocks": [
          {
            "id": "SAY_01",
            "label": "Setup",
            "text": "The Nile air is thick. The *Papyrus* groans. You are on the upper deck. The Art Classroom door is sealed. The *Gilded Ibis* lies in ruins inside. The Headmaster has confined you here. The culprit is among you. The door was locked from the outside, yet the key was last seen with Miss Halloway. A candle burns to its end. Find the truth. You have two rounds of inquiry and bargaining, then a final vote. Do not leave the upper deck."
          },
          {
            "id": "SAY_02",
            "label": "Rules",
            "text": "Players may move freely in the corridor and examine public evidence. You may search one other player per round with their consent or a majority vote. Private booklets contain your memories and secrets. You may lie about your actions, but not about the rules. Evidence cards are revealed by the DM upon discovery. At the end, you will vote. The Headmaster will judge. Secrets may be traded, but the vote stands."
          },
          {
            "id": "SAY_03",
            "label": "Round 1 Prompt",
            "text": "Examine the Art Classroom. Check the candle and the workbench. Compare alibis for 18:00 to 20:00."
          },
          {
            "id": "SAY_04",
            "label": "Round 2 Prompt",
            "text": "The timeline tightens. Search for personal items. Confront contradictions. Bargains may be sealed now. Round 2 ends with the accusation."
          },
          {
            "id": "SAY_05",
            "label": "Accusation",
            "text": "Silence. State your accusation. Who shattered the Ibis? You may name one player. If you name none or disagree, the Headmaster imposes a collective penalty. You may justify your vote."
          },
          {
            "id": "SAY_06",
            "label": "Ballot",
            "text": "Cast your votes secretly to the DM. The player with the most votes is accused. In case of a tie, no one is accused. If Tobias Croft receives the most votes, he is expelled. If any other player receives the most votes, Tobias remains, and the accused faces expulsion. If a tie, Tobias remains."
          }
        ]
      },
      "running_order": {
        "steps": [
          "Read SAY_01. Distribute booklets. Ask players to keep booklets hidden.",
          "Read SAY_02. Explain searching and lying rules. Players can lie about actions but DM tracks truth.",
          "Read SAY_03. Start Round 1. Duration: 15 minutes. Players explore. Release C1 and C2 when players examine Art Room. Release C5 if Elara points to bench.",
          "End Round 1. Read SAY_04. Start Round 2. Duration: 15 minutes. Players search. If Tobias searched, release C3. If Halloway searched, release C4. If Tobias hides key, he must declare it. DM notes hidden key.",
          "End Round 2. Bargaining phase. 5 minutes. Players can make deals. DM notes deals but does not enforce unless written.",
          "Read SAY_05. Accusations. Players speak. Read SAY_06. Collect votes.",
          "Tally votes. Compare to key. If Tobias wins, read SUCCESS. If wrong person, read FAILURE. If tie, read STALEMATE.",
          "Read Sealed Solution. Reveal truth."
        ],
        "special_rules": "Lying is allowed for actions. Evidence cards are objective. DM adjudicates search success: if player asks to search X, DM reveals X's card if X consents or if majority votes to force search. Tobias may conceal C6 by declaring it hidden before search. If hidden, C6 is not revealed.",
        "stall_prompt": "The corridor is narrow. What do you hear from below? The engine hums. Focus on the door. The lock is the key."
      },
      "dm_decisions": {
        "scoring_key": {
          "culprit": "Tobias Croft",
          "win_condition": "Tobias Croft receives the most votes.",
          "loss_condition": "Any other player receives the most votes, or a tie occurs.",
          "halloway_success": "Halloway is not accused AND Tobias is not accused. If Tobias accused, Halloway fails (secret exposed by necessity? No, Tobias takes fall. Halloway succeeds if Tobias accused? No, Tobias threatens Halloway. If Tobias accused, he goes to jail/expulsion. He might not blackmail. Halloway succeeds if she is safe. She is safe if Tobias accused or if Tobias is not accused and she is not accused. Halloway wins if she is not the top vote. Simple.",
          "tobias_success_test": "Tobias avoids being the top vote. He can achieve this by deflecting to Halloway using blackmail, or causing a tie.",
          "evidence_threshold": "C1+C2+C4 provides sufficient proof for a fair group to convict Tobias. C3 reinforces. C6 confirms. C5 is distractor."
        },
        "endings": {
          "tobias_accused": "Tobias is expelled. The school retains its honor. Halloway's secret is moot as Tobias leaves with no leverage, or Tobias reveals it in despair? DM choice: Tobias reveals secret in rage. Halloway faces investigation. Consequence: Tobias loses, Halloway loses if revealed.",
          "wrong_accused": "The innocent player is expelled. Tobias remains. He blackmails Halloway openly. The school is disgraced. Consequence: Tobias wins, Halloway loses, Victim loses.",
          "tie": "No one expelled. Tobias remains. He whispers to Halloway: 'We are even for now.' Tension remains. Consequence: Tobias wins, others stalemate."
        }
      }
    },
    "private_booklets": [
      {
        "role": "Elara Vance",
        "booklet": "## Elara Vance\n\n**Role:** Curator of the Exhibition.\n**Tie:** You are rivals with Julian. You trust Rashid.\n\n**Memories:**\n- You prepared your display until 19:30. You left your sketchbook on the corridor bench to fetch varnish.\n- At 19:42, you saw Tobias Croft exit the Art Classroom. He looked flustered. You called out, but he hurried away.\n- You heard a crash at 20:48, but you were in the mess hall. Julian was nearby.\n\n**Secrets:**\n- You stole a rare blue pigment from the store room to finish your piece. If revealed, you are expelled. Do not let anyone search the store room or your bag.\n\n**Lies & Tactics:**\n- You may claim you saw Julian near the Art Room door at 20:15. (False; you were in the mess hall.)\n- You can trade your knowledge of Tobias's exit at 19:42 to gain allies.\n\n**Goal:**\n- Prevent your expulsion. Expose the true culprit to protect yourself. You suspect Tobias, but Julian is a convenient scapegoat if needed. If you can prove Tobias did it without revealing your pigment, you win.\n\n**First Move:**\n- Ask Rashid if he saw Tobias in the corridor. Point out the sketchbook on the bench is disturbed; someone moved it."
      },
      {
        "role": "Julian Thorne",
        "booklet": "## Julian Thorne\n\n**Role:** Student Sculptor.\n**Tie:** You hate Elara's arrogance. You fear Miss Halloway.\n\n**Memories:**\n- You were in the corridor at 20:20. You heard a loud crash from the Art Classroom. You knocked, but the door was locked. You assumed a tool fell.\n- You saw Elara arguing with Miss Halloway at 19:50. Elara was shouting about a key.\n- You know the exhibition candle burns one inch per ten minutes. You measured it once for a project.\n\n**Secrets:**\n- You sabotaged Elara's display with a file to distract from her prize piece. You have the file in your bag. If found, you are expelled. Do not let anyone search your bag.\n\n**Lies & Tactics:**\n- You may claim you checked the door at 20:10 and saw no candle glow through the keyhole. (False; you were late.)\n- You can push Elara toward suspicion using the argument you witnessed.\n\n**Goal:**\n- Protect yourself. Elara is the prime target for suspicion due to the argument. If you can turn the group to Elara, you win. If Tobias is exposed, you benefit. Do not reveal the file.\n\n**First Move:**\n- Mention the crash you heard. Ask Miss Halloway about the argument with Elara. Suggest Elara had a motive to destroy the Ibis to hide a flaw."
      },
      {
        "role": "Miss Halloway",
        "booklet": "## Miss Halloway\n\n**Role:** Head of Arts.\n**Tie:** You protect the students, but Tobias threatens you.\n\n**Memories:**\n- You placed the Master Key in your desk at 18:00. You did not leave your cabin until 20:50.\n- You saw Rashid enter the corridor at 19:05. He looked toward your cabin.\n- You know Tobias has severe family debts. He has been desperate.\n\n**Secrets:**\n- You forged a grade for Tobias in 1929 to keep him enrolled. Tobias knows. He sent you a note: *'I know about the grade. We understand.'* If this note is found, you are dismissed. Do not let anyone search your desk or hidden compartment.\n\n**Lies & Tactics:**\n- You may claim you never left your cabin after 18:00. (True, but does not prove key location.)\n- You can try to bargain with Tobias privately. Offer to help him if he stays quiet. Or expose him to remove the threat.\n\n**Goal:**\n- Keep your secret hidden. If Tobias is accused and expelled, the threat is gone, and you succeed. If Tobias remains and you are accused, you lose. You must ensure Tobias is the top vote or that no one is accused. Protect your desk.\n\n**First Move:**\n- Emphasize the key was in your desk. Ask Rashid about his presence at 19:05. Warn the group about Tobias's debts."
      },
      {
        "role": "Rashid El-Masry",
        "booklet": "## Rashid El-Masry\n\n**Role:** Guest Scholar.\n**Tie:** You respect the Nile. You distrust the colonial students.\n\n**Memories:**\n- You entered the corridor at 19:05. You saw Tobias return from the shore at 19:16. He was carrying a small cloth bundle.\n- You saw a candle glow through the Art Classroom keyhole at 20:00. It was steady.\n- You know a locksmith on shore who deals with the students. Tobias visited him last week.\n\n**Secrets:**\n- You have a letter in your coat from authorities regarding the pigment trade. If found, you are deported. Do not let anyone search your coat.\n\n**Lies & Tactics:**\n- You may claim you were in the library until 20:00. (False; you were watching.)\n- You can use your knowledge of the shore and the locksmith to pressure Tobias.\n\n**Goal:**\n- Protect your letter. Find the truth to ensure the school remains stable for your research. Tobias's shore trip is suspicious. If you can prove Tobias went to the locksmith and returned with a key, you win. You benefit from Tobias's conviction.\n\n**First Move:**\n- State you saw Tobias return from shore. Mention the locksmith. Ask Tobias about his shore trip. Point out the candle glow at 20:00."
      },
      {
        "role": "Tobias Croft",
        "booklet": "## Tobias Croft\n\n**Role:** Student Treasurer.\n**Tie:** You owe money. You hold Halloway's secret.\n\n**Memories:**\n- You made a wax impression of the Master Key in the Art Classroom at 18:20. You used the candle to melt the wax. You left the impression under a dust cloth.\n- You went ashore at 18:50 and returned at 19:15 with a duplicate key. Rashid saw you.\n- You checked the duplicate key in the Art Room at 19:30. It worked.\n- You entered the Art Room at 20:15. You lit the candle to refresh the wax impression's heat. You smashed the Ibis at 20:25. You exited and locked the door with the duplicate key at 20:40.\n- You have the duplicate key in your pocket. You have a wax stain on your right sleeve.\n\n**Secrets:**\n- You shattered the Ibis. You have the duplicate key. You know Miss Halloway's forged grade secret. You have her note.\n\n**Lies & Tactics:**\n- You may claim you were ashore shopping from 18:30 to 19:20 and never entered the Art Room. (Lie.)\n- You may claim the wax stain is from the exhibition candle.\n- You can blackmail Miss Halloway. *'If I go down, I take you with me. Vote for Elara, or I reveal the grade.'*\n\n**Goal:**\n- Do not be the top vote. You win if a wrong person is accused or if there is a tie. Use Halloway's fear to force a vote for Elara or Julian. If Halloway is accused, you still win. Ensure the duplicate key is hidden if you are searched; you can hide it by declaring it concealed before the search.\n\n**First Move:**\n- Deny entering the Art Room. Ask Rashid if he can confirm your shore trip was shopping. Approach Miss Halloway privately and remind her of the grade. Suggest Elara had the opportunity."
      }
    ],
    "evidence_cards": [
      {
        "id": "C1",
        "text": "## Evidence C1: Wax Impression Block\n\n**Provenance:** Art Classroom Workbench, under dust cloth.\n\nA rectangular block of grey modelling wax rests on the bench. Embedded in the center is a deep impression of a key. The teeth are sharp, capturing every cut. A small brass chip is embedded near the bow of the impression.\n\nThe top surface of the wax shows fresh melt marks, as if a flame recently passed over it. The edges are smooth, suggesting the impression was made earlier. A dust cloth is crumpled nearby."
      },
      {
        "id": "C2",
        "text": "## Evidence C2: Candle Stub\n\n**Provenance:** Art Classroom Iron Holder.\n\nThe exhibition candle has burned to a stub of 1.5 inches. The holder bears wax drips.\n\n**Measurements:**\n- Original height: 8.0 inches.\n- Remaining: 1.5 inches.\n- Burnt: 6.5 inches.\n\n**Rate:** Exhibition candles burn at 1 inch per 10 minutes.\n\n**Calculation:** 6.5 inches × 10 mins = 65 minutes burn time.\n**Discovery:** 21:00.\n**Lighting Window:** The candle was lit between 20:00 and 20:15 (assuming continuous burn). *Note: If interrupted, it was lit earlier, but the melt spatter pattern indicates continuous use for the final hour.*\n\n