import sys, json
from PIL import Image, ImageDraw, ImageFont, ImageStat
F='/usr/share/fonts/opentype/inter/Inter-%s.otf'
import os
def f(w,s):
    for path in (F%w,'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(path): return ImageFont.truetype(path,s)
    return ImageFont.load_default()
W,H=1200,630
ACC={'Shopping':(250,204,21),'Phone How-Tos':(96,165,250),'Music Apps':(74,222,128),'Subscriptions':(251,146,60),'AI Training':(96,165,250),'Search':(56,189,248),'CRM':(76,201,240),'Automation':(255,138,61),'AI Coding':(167,139,250),'AI Video':(244,114,182),'AI Images':(250,204,21),
     'AI Writing':(52,211,153),'AI Assistants':(251,146,120),'AI Productivity':(45,212,191),'AI Meetings':(129,140,248),
     'AI Explainers':(96,165,250),'AI Hardware':(251,191,36),'Robots':(248,113,113),'AI Safety':(74,222,128),'AI Presentations':(232,121,249),'Gaming':(45,212,191),'AI Models':(129,140,248),'AI Agents':(52,211,153),'AI Privacy':(94,234,212),'AI Developer Tools':(45,212,191),'AI Infrastructure':(56,189,248),'AI Shopping':(250,204,21),'AI Music':(244,114,182),'AI Phones':(96,165,250),'AI Social Media':(129,140,248),'AI Search':(96,165,250),'AI Business':(45,212,191),'Online Safety':(74,222,128),'Messaging Apps':(74,222,128),'AI 3D':(45,212,191),'AI Browsers':(251,146,60),'AI Voice':(192,132,252),'AI in Cars':(56,189,248),'AI Email':(45,212,191),'AI Customer Service':(251,191,36)}
POSTS={
 'how-to-turn-off-windows-notifications-do-not-disturb':('PC How-Tos','Turn off Windows notifications'),
 'chatgpt-desktop-app-download-free-what-it-does':('AI Assistants','ChatGPT desktop app'),
 'amazon-recall-scam-text-call-refund-how-to-check':('Online Safety','Fake Amazon recall texts'),
 'claude-subscription-plans-free-pro-max-ultra':('AI Assistants','Claude plans and prices'),
 'best-free-note-taking-apps-apple-notes-google-keep-onenote-notion':('PC How-Tos','Best free note-taking apps'),
 'how-to-stop-app-tracking-iphone-ask-app-not-to-track':('Phone How-Tos','Stop apps tracking you on iPhone'),
 'how-to-cancel-amazon-prime':('Subscriptions','How to cancel Amazon Prime'),
 'best-free-video-editor-pc-mac-iphone':('PC How-Tos','Best free video editor'),
 'how-to-stop-spam-calls-iphone-android':('Phone How-Tos','Stop spam calls on your phone'),
 'how-to-cancel-hbo-max':('Streaming','How to cancel HBO Max'),
 'smart-tv-acr-what-it-is-how-to-turn-off-samsung-lg':('Online Safety','Smart TV tracking: opt out'),
 'how-to-fix-windows-update-error':('PC How-Tos','Fix a Windows update error'),
 'how-to-check-if-a-product-is-recalled-cpsc-holiday-gifts':('Shopping','Is your product recalled?'),
 'how-to-transfer-whatsapp-to-new-phone':('Messaging Apps','Move WhatsApp to a new phone'),
 'best-free-antivirus-windows-is-windows-security-enough':('Online Safety','Free antivirus for Windows?'),
 'gift-card-scams-holiday-what-to-do-if-you-paid':('Online Safety','Gift card scam: if you paid'),
 'best-free-password-manager-apple-google-bitwarden':('Online Safety','Best free password manager'),
 'how-to-cancel-adobe-subscription-fee-refund-free-trial':('Subscriptions','How to cancel Adobe: fees, refunds'),
 'how-to-screen-record-iphone':('Phone How-Tos','Screen record on iPhone'),
'chatgpt-go-vs-plus-what-you-get-for-8-vs-20':('AI Assistants','ChatGPT Go vs Plus'),
 'how-to-cancel-fox-one-subscription':('Streaming','How to cancel Fox One'),
 'holiday-return-policy-2026-amazon-target-walmart-best-buy':('Shopping','Holiday return policy 2026'),
 'how-to-factory-reset-iphone':('Phone How-Tos','How to factory reset an iPhone'),
 'how-to-change-wifi-password':('Online Safety','How to change your WiFi password'),
'how-to-track-santa-2026-norad-google':('Holidays','How to track Santa 2026'),
    'netflix-plans-and-prices-us-ads-standard-premium':('Streaming','Netflix plans and prices'),
    'how-to-cancel-subscription-iphone-android-free-trial':('Subscriptions','Cancel a subscription: iPhone, Android'),
    'ios-27-parental-controls-how-to-set-up':('Phone How-Tos','iOS 27 parental controls'),
    'christmas-shipping-deadlines-2026-usps-ups':('Shopping','Christmas shipping deadlines 2026'),
    'how-to-transfer-data-to-new-iphone':('Phone How-Tos','Move to a new iPhone, step by step'),
    'how-to-remove-malware-from-android-phone':('Online Safety','Remove malware from Android'),
    'how-to-back-up-iphone-icloud-computer':('Phone How-Tos','Back up your iPhone, step by step'),
    'youtube-recap-2026-how-to-see-it-why-not-showing':('Music Apps','YouTube Recap 2026: see yours'),
    'chatgpt-health-what-it-is-who-can-use-privacy':('AI Privacy','ChatGPT Health: who, what, privacy'),
    'free-stock-photos-no-attribution-rules':('PC How-Tos','Free stock photos: need credit?'),
    'how-to-clear-cache-on-android':('Phone How-Tos','How to clear cache on Android'),
    'apple-music-replay-2026-how-to-see-it-why-missing':('Music Apps','Apple Music Replay 2026: see yours'),
    'gemini-spark-tasks-in-gemini-free-how-to-turn-off':('AI Assistants','What happened to Gemini Spark?'),
    'social-security-scam-email-fake-statement-cola-how-to-check':('Online Safety','Social Security scam email? Check it'),
    'chatgpt-caricature-trend-prompt-how-to-is-it-safe':('AI Images','ChatGPT caricature trend: is it safe?'),
 'iphone-17e-price-699-vs-iphone-17-which-to-buy':('AI Phones','iPhone 17e is now $699'),
 'apple-creator-studio-price-whats-included-how-to-cancel':('Subscriptions','Apple Creator Studio: price'),
 'xbox-game-pass-price-tiers-how-to-cancel':('Gaming','Xbox Game Pass: price, cancel'),
 'spotify-wrapped-2026-how-to-see-it-why-missing':('Music Apps','Spotify Wrapped 2026: see yours'),
 'iphone-duo-price-release-date-what-to-check-before-buying':('AI Phones','iPhone Duo: price and catches'),
 'amazon-prime-settlement-200-refund-who-qualifies':('Subscriptions','Amazon Prime refund: up to $200'),
'punchbowl-evite-paperless-post-invite-scam-how-to-check':('Online Safety','Fake party invite? Check first'),
'how-to-cancel-spotify-premium':('Music Apps','How to cancel Spotify Premium'),
'how-to-cancel-youtube-tv':('Subscriptions','How to cancel YouTube TV'),
    'how-to-cancel-peacock':('Streaming','How to cancel Peacock'),
    'how-to-cancel-hulu-pause-subscription':('Streaming','How to cancel or pause Hulu'),
    'how-to-redeem-gift-card-apple-google-play-playstation-nintendo':('Shopping','How to redeem a gift card'),
'hermes-agent-what-it-is-cost-install-safety':('AI Agents','What is Hermes Agent?'),
'gemini-3-5-pro-release-status-what-to-use-instead':('AI Models','Gemini 3.5 Pro: status'),
'chatgpt-christmas-photo-how-to-make-one':('AI Images','ChatGPT Christmas photo'),
'google-ai-professional-certificate-cost-courses-free':('AI Training','Google AI certificate'),
'higgsfield-ai-what-it-is-free-plan-price-commercial-use':('AI Video','Higgsfield AI explained'),
'opencode-what-it-is-cost-install-safety':('AI Coding','What is OpenCode?'),
'gemini-notebook-what-it-is-free-limits-plans':('AI Productivity','Gemini Notebook explained'),
'openclaw-what-it-is-cost-install-safety':('AI Agents','What is OpenClaw?'),
'claude-skills-what-they-are-how-to-add-one':('AI Assistants','Claude skills explained'),
'claude-docs-what-it-is-who-gets-it-export':('AI Productivity','Claude Docs explained'),
'github-copilot-skills-how-to-add-skill-md':('AI Coding','GitHub Copilot skills'),
'google-authenticator-new-phone-transfer-codes':('Online Safety','Authenticator on a new phone'),
'how-to-use-chatgpt-effectively':('AI Assistants','How to use ChatGPT well'),
'copilot-cowork-what-it-is-who-gets-it-price':('AI Productivity','Copilot Cowork explained'),
'gemini-4-carbon-who-can-use-it-api-price':('AI Models','Gemini 4 Carbon explained'),
'claude-duet-what-it-is-who-can-get-it':('AI Agents','Claude Duet explained'),
'gemini-omni-video-who-can-use-it-price-limits':('AI Video','Gemini Omni explained'),
'claude-opus-5-5-price-who-gets-it-what-changed':('AI Models','Claude Opus 5.5 explained'),
 'chatgpt-ads-who-sees-them-how-to-turn-off-personalization':('AI Assistants','ChatGPT ads, explained'),
 'claude-cowork-what-it-is-who-gets-it-price':('AI Agents','Claude Cowork: what it is and costs'),
    'how-to-delete-chatgpt-account-cancel-subscription':('AI Privacy','Delete your ChatGPT account'),
    'china-humanoid-robot-export-controls-december-29-explained':('Robots',"China's robot export controls"),
    'amazon-ergo-open-weights-model-price-licence-download-size':('AI Models','Amazon Ergo, explained'),
    'aws-trainium4-trainium3sr-explained-what-amazon-claims':('AI Hardware','AWS Trainium4 and Trainium3SR'),
    'gemini-4-live-translate-who-gets-it-languages':('AI Voice','Gemini 4 Live Translate'),
    'android-december-2026-update-drop-features-who-gets-them':('AI Phones','Android December 2026 update'),
'aws-context-generally-available-agent-units-pricing-explained':('AI Developer Tools','AWS Context, explained'),
'openai-daybreak-amazon-bedrock-credits-red-blue-access-explained':('AI Infrastructure','OpenAI Daybreak on Amazon Bedrock'),
'aws-reinvent-2026-physical-ai-sessions-robots-world-models-explained':('Robots','re:Invent 2026 physical AI, explained'),
'nvidia-openshell-agent-sandbox-explained-requirements-limits':('AI Safety','Nvidia OpenShell, explained'),
'claude-apple-watch-app-voice-requirements-permissions-explained':('AI Assistants','Claude on Apple Watch, explained'),
'nvidia-nemotron-4-open-models-december-1-what-you-can-use-now':('AI Models','Nvidia open models, now and later'),
'amazon-connect-customer-ai-resolutions-predictive-insights-costs':('AI Customer Service','Amazon Connect adds AI for support'),
'eu-ai-act-december-2-2026-nudifier-ban-marking-deadline':('AI Policy','EU AI Act: what changes 2 December'),
'cursor-is-now-grok-build-what-changes-december-7':('AI Coding','Cursor is now Grok Build'),
'siri-ai-news-answers-publisher-partners-who-can-use-it':('AI Search','Siri AI adds news partners'),
'claude-projects-beta-team-enterprise-december-9-default':('AI Agents','Claude Projects for Team and Enterprise'),
'google-search-history-ai-training-opt-out-how-to':('AI Privacy','Google Search and AI training'),
'serve-robotics-nvidia-delivery-robots-physical-ai-explained':('Robots','Serve Robotics and Nvidia: what is new'),
'microsoft-copilot-november-2026-cowork-auto-workspaces-interpreter-explained':('AI Productivity','Copilot November 2026 update'),
'eleven-v4-turbo-elevenlabs-pricing-100000-character-limit-explained':('AI Voice','ElevenLabs Eleven v4 explained'),
'claude-plugins-page-team-skills-setting-november-30':('AI Assistants',"Claude's new Plugins page"),
'aws-quick-docs-sheets-slides-preview-dates-plan-costs':('AI Productivity','AWS Quick: docs, sheets, slides'),
'wp-rocket-cve-2026-125812-update-check-wordpress-site':('Online Safety','WP Rocket flaw: update and check'),
'gemini-in-gmail-summaries-help-me-write-free-turn-off':('AI Email','Gemini in Gmail: your controls'),
'google-december-2026-core-update-what-to-check':('Search',"Google's December core update"),
'australia-digital-duty-of-care-law-explained-ai-chatbots':('AI Policy',"Australia's online duty of care"),
'zoom-december-2026-ai-features-deepfake-detection-my-notes':('AI Meetings','Zoom AI: what is due in December'),
 'gemini-car-personal-intelligence-android-auto-turn-off':('AI in Cars','Gemini in your car: your controls'),
 '1password-security-incident-november-2026-what-to-check':('Online Safety','1Password incident: what to check'),
 'robotera-china-post-humanoid-robots-parcel-numbers-explained':('Robots',"China Post's parcel robots"),
 'chatgpt-intelligent-ui-explained-how-to-get-simpler-answers':('AI Explainers','ChatGPT Intelligent UI, explained'),
 'gpt-live-1-1-explained-voice-agent-price-standby':('AI Voice','GPT-Live-1.1 voice costs'),
 'firefox-smart-window-explained-models-privacy-turn-off':('AI Browsers','Firefox Smart Window, explained'),
 'mistral-large-4-open-weights-explained-licence-hardware-price':('AI Models','Mistral Large 4 goes open weight'),
 'canada-ai-compute-access-fund-2026-who-can-apply':('AI Business','Canada AI compute funding'),
 'artex-ai-attack-framework-small-business-defences':('AI Safety','ARTEX AI attacks: what to check'),
 'llama-cpp-amd-benchmark-dashboard-ryzen-radeon-explained':('AI Hardware','Local AI speed on AMD chips'),
'world-labs-atlas-3d-world-model-explained':('AI 3D','World Labs Atlas, explained'),
'whatsapp-scheduled-messages-how-to-business-app-options':('Messaging Apps','WhatsApp scheduled messages'),
'google-workspace-mcp-cli-agent-rules-2027-explained':('AI Developer Tools','Workspace AI agent rules for 2027'),
'glinet-router-kvm-malware-goodcloud-update-steps':('Online Safety','GL.iNet router malware: act now'),
'claude-watermarks-content-credentials-explained':('AI Explainers','Claude watermarks, explained'),
'copilot-code-review-billing-organization-december-30-how-to':('AI Coding','Copilot review billing changes'),
'magi-2-video-model-explained-price-and-limits':('AI Video','MAGI-2 video model, explained'),
'google-home-november-2026-update-explained':('Smart Home','Google Home: what changed'),
'claude-artifacts-install-as-app-mac-windows-how-to':('AI Productivity','Claude artifacts as desktop apps'),
'inkling-2-mini-local-ai-model-what-computer-you-need':('AI Models','Run Inkling 2 Mini at home?'),
'drupal-installer-attacks-november-2026-update-steps':('Online Safety','Drupal attacks: update now'),
'openai-openworks-free-ai-help-small-businesses-explained':('AI Business','OpenAI OpenWorks, explained'),
'new-york-ai-chatbot-toy-ban-explained':('AI Policy',"New York's AI chatbot toy ban"),
 'holiday-shopping-scams-search-ads-ftc-checklist':('Online Safety','Spot holiday shopping scam ads'),
 'chatgpt-codex-shared-usage-limit-december-explained':('AI Assistants','ChatGPT shared limits, explained'),
 'google-ai-mode-wallet-drive-connect-explained':('AI Search','AI Mode meets Wallet and Drive'),
 'xpeng-iron-humanoid-robot-timeline-explained':('Robots','XPENG IRON robot: the planned dates'),
 'facebook-your-algorithm-controls-explained':('AI Social Media','Facebook Your Algorithm, explained'),
 'android-gemini-intelligence-november-pixel-drop-explained':('AI Phones','Gemini Intelligence on Android'),
 'tidal-ai-music-ban-december-9-explained':('AI Music','Tidal AI music ban, explained'),
 'ncsc-agentic-cyber-attacks-eight-checks-explained':('AI Safety','AI agent attacks: eight checks'),
 'black-friday-2026-google-price-tracking-how-to':('AI Shopping','Check Black Friday deals on Google'),
 'wall-oss-1-0-robot-model-explained':('Robots','WALL-OSS-1.0, explained'),
 'gemini-notebook-interactive-sites-explained':('AI Productivity','Gemini Notebook sites, explained'),
 'openai-images-2-6-gifs-explained':('AI Images','OpenAI Images 2.6, explained'),
    'deepmind-quantum-agents-lean-verified-explained':('AI Research','AI agents and quantum algorithms'),
    'canva-mcp-ai-assistants-explained-what-canva-says':('AI Developer Tools','Canva inside AI assistants'),
 'shirudo-openai-cisco-ebpf-shields-explained':('AI Safety','Shirudo shields, explained'),
 'claude-ship-pr-review-steward-approvals-explained':('AI Coding','Claude Ship, explained'),
 'openai-chatgpt-wallet-agent-payments-explained':('AI Agents','ChatGPT Wallet, explained'),
 'seedance-2-5-explained-what-bytedance-says':('AI Video','Seedance 2.5, explained'),
    'google-tpu-8tx-8i-max-explained-what-google-says':('AI Hardware','Google TPU 8tx and 8i Max'),
 'openai-codex-sandbox-explained-how-it-limits-commands':('AI Coding','Codex sandbox, explained'),
 'openai-perplexity-intelligence-metric-explained':('AI Safety','OpenAI perplexity metric, explained'),
 'gemini-api-tool-retrieval-explained-what-google-says':('AI Developer Tools','Gemini Tool Retrieval, explained'),
 'signal-screen-security-microsoft-recall-explained':('AI Privacy','Signal Screen Security, explained'),
 'cloudflare-clef-decision-models-explained':('AI Models','Cloudflare Clef explained'),
'claude-personal-finance-beta-explained':('AI Assistants','Claude Personal Finance, explained'),
'nvidia-vera-cpu-agents-explained':('AI Hardware','Nvidia Vera CPU, explained'),
'google-agent-compute-engine-substrate-sandbox-explained':('AI Infrastructure','Google agent sandboxes, explained'),
'meta-muse-personal-agent-voice-explained':('AI Assistants','Meta Muse, explained'),
'copilotforce-salesforce-microsoft-explained':('AI Productivity','Copilotforce, explained'),
'adobe-firefly-max-2026-agents-explained':('AI Images','Adobe Firefly at MAX, explained'),
'openai-dots-always-on-agent-explained':('AI Agents','OpenAI dots, explained'),
'claude-fable-5-2-explained-what-anthropic-says':('AI Assistants','Claude Fable 5.2, explained'),
'gpt-6-cyber-daybreak-access-explained':('AI Safety','GPT-6 Cyber, explained'),
'claude-meetings-beta-explained-what-team-enterprise-get':('AI Meetings','Claude Meetings, explained'),
'gemini-4-neon-explained-what-google-says':('AI Models','Gemini 4 Neon, explained'),
'gemini-computer-use-mac-explained-what-google-says':('AI Assistants','Gemini on Mac, explained'),
'gemini-task-mode-explained-what-google-says':('AI Assistants','Gemini Task mode, explained'),
'lg-nvidia-robot-data-factory-explained-what-is-confirmed':('Robots','LG robot Data Factory, explained'),
'agibot-worken-robot-work-metric-explained':('Robots','AGIBOT Worken, explained'),
'cloudflare-clairic-extraction-model-explained':('AI Models','Cloudflare Clairic, explained'),
'vs-code-1-147-send-later-browser-use-explained':('AI Coding','VS Code 1.147, explained'),
'ring-drone-cam-rover-cam-security-robots-what-is-reported':('Robots','Ring patrol robots, explained'),
'openai-jalapeno-inference-chip-explained-what-is-claimed':('AI Hardware','OpenAI Jalapeno chip, explained'),
'canva-ai-off-switch-what-it-turns-off':('AI Productivity','Canva AI off switch, explained'),
'paris-ai-safety-declaration-explained-what-it-commits-to':('AI Safety','Paris AI Safety Call, explained'),
'mai-code-2-copilot-explained-what-microsoft-claims':('AI Coding','Microsoft MAI Code 2, explained'),
'gemini-decisions-api-explained-what-it-does':('AI Developer Tools','Gemini Decisions API, explained'),
'businesses-in-chatgpt-small-business-explained':('AI Assistants','Businesses in ChatGPT, explained'),
'ai-chat-training-opt-out-claude-gemini-how-to':('AI Privacy','Stop AI training on your chats'),
'lazarus-backdoor-ai-agents-explained':('AI Safety','Lazarus backdoor, explained'),
'claude-sheets-whiteboards-data-what-is-beta':('AI Productivity','Claude Sheets and Whiteboards'),
'microsoft-ai-transparency-initiative-explained':('AI Safety','Microsoft AI Transparency, explained'),
    'antigravity-teamwork-multi-agent-explained':('AI Coding','Antigravity Teamwork, explained'),
'gta-6-launch-week-what-is-confirmed':('Gaming','GTA 6 launch week: what is confirmed'),
'google-vids-free-ai-video-limits-and-how-to-start':('AI Video','Google Vids free AI video'),
'apple-homeview-explained-who-its-for':('AI Hardware','Apple HomeView, explained'),
'ai-shopping-agents-what-is-live-and-how-to-stay-safe':('AI Agents','AI shopping agents: what is live?'),
'gemini-4-hydrogen-explained-which-model-to-use':('AI Models','Gemini 4 Hydrogen, explained'),
'home-robots-2026-on-sale-vs-demo':('Robots','Home robots: on sale or just demos?'),
'ai-presentation-makers-pricing-compared':('AI Presentations','AI slide makers: what each charges'),
'samsung-intelligent-eyewear-ai-glasses-explained':('AI Hardware',"Samsung's first AI glasses"),
'ai-tool-customer-data-checklist':('AI Safety','Before AI sees customer data'),
'what-are-ai-agents-plain-english':('AI Explainers','AI agents in plain English'),
'ai-assistant-client-proposal-in-20-minutes':('AI Assistants','Write a client proposal in 20 minutes'),
'free-crm-for-small-business-compared':('CRM','Free CRM for small business, compared'),
'hubspot-free-crm-limits':('CRM','HubSpot free CRM: what you get and where the limits are'),
'zoho-crm-free-edition':('CRM','Zoho CRM free edition: what 3 users get'),
'zoho-crm-vs-hubspot-paid-plans':('CRM','Zoho CRM vs HubSpot: what paid plans cost'),
'zapier-vs-make-pricing':('Automation','Zapier vs Make: what the same workflow costs'),
'zapier-alternatives-pricing':('Automation','Zapier alternatives and what each one charges'),
'free-automation-plans-compared':('Automation','Free automation plans compared'),
'n8n-vs-zapier-vs-make':('Automation','n8n vs Zapier vs Make: how usage is counted'),
'claude-vs-chatgpt-plans':('AI Assistants','Claude vs ChatGPT: what each plan includes'),
'notion-ai-vs-chatgpt-vs-claude-for-notes':('AI Productivity','Notion AI vs ChatGPT vs Claude for notes'),
'ai-coding-assistants-pricing-compared':('AI Coding','AI coding assistants: pricing compared'),
'ai-video-generators-pricing-compared':('AI Video','AI video generators: pricing and credits'),
'ai-image-generators-pricing-compared':('AI Images','AI image generators: plans and limits'),
'ai-generated-text-commercial-use':('AI Writing','Can you use AI-generated text commercially?'),
'gemini-4-argon-api-pricing-december-1':('AI Assistants','Gemini 4 Argon price doubles on Dec 1'),
'ai-meeting-notetakers-pricing-compared':('AI Meetings','AI meeting notetakers: what each charges'),
'gpt-6-2-astra-sol-explained-which-one-for-everyday-work':('AI Models','GPT-6.2 Astra and Sol'),
'googlebook-gemini-laptops-what-google-has-confirmed':('AI Hardware','Googlebook explained'),
'qwen4-max-explained-what-is-claimed':('AI Models','Qwen4-Max, explained'),
'us-hyperscale-data-centers-electricity-study-explained':('AI Infrastructure','Data center power use'),
'embodied-ai-air-factory-robot-explained':('Robots','Swiss factory robot AIR'),
'genie-4-project-genie-explained-who-can-use-it':('AI Video','Genie 4 explained'),
'apple-intelligence-siri-ai-daily-limits-icloud-plus-explained':('AI Phones','Siri AI daily limits and iCloud+'),
}
def wrap(d,t,font,maxw):
    lines=[];cur=''
    for w in t.split():
        x=(cur+' '+w).strip()
        if d.textlength(x,font=font)<=maxw: cur=x
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def fallback_bg(acc,seed):
    # Procedural branded background used when no AI background is available (no image key / generation failed).
    import random,math
    r=random.Random(seed); im=Image.new('RGB',(H,H),(14,20,34)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(H,y)],fill=(int(14+acc[0]*0.18*t),int(20+acc[1]*0.18*t),int(34+acc[2]*0.22*t)))
    ov=Image.new('RGBA',(H,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
    for _ in range(7):
        cx,cy,rad=r.randint(0,H),r.randint(0,H),r.randint(60,240)
        od.ellipse((cx-rad,cy-rad,cx+rad,cy+rad),fill=acc+(r.randint(18,48),))
    for k in range(5):
        od.line([(0,H*k//5+r.randint(-40,40)),(H,H*k//5+r.randint(-120,120))],fill=acc+(60,),width=3)
    return Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
def make(slug,out,cat=None,head=None):
    if cat is None: cat,head=POSTS[slug]
    if cat not in ACC: ACC[cat]=(96,165,250)
    acc=ACC[cat]
    bgp=f'/tmp/covers/{slug}_bg.jpg'
    bg=(Image.open(bgp).convert('RGB').resize((H,H),Image.LANCZOS) if os.path.exists(bgp) else fallback_bg(acc,slug))
    st=ImageStat.Stat(bg.crop((0,0,40,H))); pc=tuple(int(c*0.22) for c in st.mean)
    im=Image.new('RGB',(W,H),pc); im.paste(bg,(W-H,0))
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
    x0=W-H; fw=260
    for i in range(fw):
        od.line([(x0+i,0),(x0+i,H)],fill=pc+(int(255*(1-i/fw)**1.6),))
    im=Image.alpha_composite(im.convert('RGBA'),ov); d=ImageDraw.Draw(im)
    # brand
    d.rounded_rectangle((60,56,100,96),9,fill=acc); d.text((70,59),'S',font=f('Black',30),fill=(10,16,30))
    d.text((114,60),'STACKBROOK',font=f('Bold',28),fill='white')
    # pill
    pf=f('Bold',22); tw=d.textlength(cat.upper(),font=pf)
    d.rounded_rectangle((60,150,60+tw+36,190),20,fill=acc); d.text((78,155),cat.upper(),font=pf,fill=(10,16,30))
    # headline fit
    for size in (62,58,54,50,46,42):
        hf=f('Black',size); L=wrap(d,head,hf,500)
        if len(L)<=4: break
    y=222
    for ln in L:
        d.text((60,y),ln,font=hf,fill='white'); y+=int(size*1.15)
    d.rectangle((60,H-86,150,H-80),fill=acc)
    d.text((60,H-66),'stackbrook.com',font=f('Medium',24),fill=(200,208,222))
    im.convert('RGB').save(out,quality=88,optimize=True)
if __name__=='__main__':
    import os
    os.makedirs('/tmp/covers/out',exist_ok=True)
    for s in POSTS: make(s,f'/tmp/covers/out/{s}-cover.jpg')
