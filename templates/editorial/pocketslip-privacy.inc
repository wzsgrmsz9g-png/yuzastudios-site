<h1>Pocketslip — Privacy Policy</h1>
<p>Pocketslip (formerly called Receiptly) is published by Yuza Studios, the studio name of Clay Cavanagh (the App Store seller).</p>
<p class="meta"><strong>Effective date:</strong> 1 January 2027<br>
<strong>Contact:</strong> <a href="mailto:support@yuzastudios.com">support@yuzastudios.com</a></p>
<p>Share from Gmail &amp; Apple Mail works in Pocketslip 1.3 today; direct one-tap Gmail sync is built and pending Google OAuth verification before public rollout.</p>
<h2>The short version</h2>
<ul>
<li>Pocketslip reads your receipts <strong>on your iPhone</strong>. Your receipts, photos and scanned text stay on your device.</li>
<li>If you have <strong>Pocketslip Pro</strong>, you can choose to turn on <strong>iCloud sync</strong>. Your receipts and photos are then also stored in <strong>your own private iCloud</strong>, using Apple's CloudKit. Receipt pictures made from a connected Gmail or Outlook account aren't included. We can't see or access that copy.</li>
<li>We <strong>do not collect</strong> any data. Pocketslip has no account, no sign-in and no bank linking, and we run no server for it. iCloud sync uses your own iCloud, not a server of ours.</li>
<li>Pocketslip has <strong>no analytics, no advertising and no third-party SDKs</strong>, and it <strong>does not track you</strong>.</li>
<li>Subscriptions are sold and billed by <strong>Apple</strong>. We never see your payment details.</li>
</ul>
<h2>What Pocketslip is</h2>
<p>Pocketslip is an iPhone app for saving and organising receipts. You can add a receipt in several ways:</p>
<ul>
<li>take a photo, or scan a document with the camera</li>
<li>pick photos</li>
<li>open a file (PDF, image or email)</li>
<li>paste text</li>
<li>share a receipt to Pocketslip from another app</li>
<li>filter and import emailed receipts on your device via iOS Shortcuts</li>
<li>optionally connect Gmail or Outlook directly on your device to import emailed receipts</li>
</ul>
<p>Pocketslip reads the merchant, date, total and other details, and keeps everything on your device. If you turn on iCloud sync (Pro only), it also keeps a copy in your private iCloud.</p>
<h2>How your receipts are read: on your device</h2>
<ul>
<li>Pocketslip reads text with Apple's <strong>Vision</strong> framework, Apple's document scanner (<strong>VisionKit</strong>) and <strong>PDFKit</strong> for PDFs. All of these run on your iPhone.</li>
<li>On iOS 26 and later, where Apple's on-device model is available, Pocketslip may also use Apple's <strong>on-device Foundation Models</strong> to filter non-receipt promos, help pick out receipt details and summarize on-device Ask My Money answers. This model also runs on your iPhone.</li>
<li>Promotional marketing emails, newsletters and shipping alerts without a completed purchase total are discarded on your iPhone before saving, and never count against free scan limits.</li>
<li>Receipt X-Ray scans camera frames locally using Apple's Vision framework to detect totals and items on your iPhone without recording raw video or uploading camera frames.</li>
<li>Ask My Money answers questions strictly from your receipts saved on your device using local calculations. No external AI service or third-party cloud model is ever used.</li>
<li>Pocketslip does not send your receipts to us, to Apple or to anyone else to be read.</li>
<li>Reading receipts doesn't need an internet connection. Apart from optional iCloud sync and any optional on-device email account you choose to connect (Gmail or Outlook), described below, Pocketslip makes no network requests of its own.</li>
</ul>
<h2>Data stored on your device</h2>
<p>Pocketslip stores the following on your iPhone, in the app's own storage:</p>
<ul>
<li><strong>Saved receipts:</strong> the details Pocketslip read (such as merchant, date, amounts, currency and category), any notes you add, the receipt image or images, and the receipt text.</li>
<li><strong>Learned categories:</strong> when you change a receipt's category, Pocketslip remembers that choice for that merchant so it can suggest it next time.</li>
<li><strong>Usage counter:</strong> how many scans you've used this month on the free plan.</li>
<li><strong>Subscription status:</strong> this is read from Apple's StoreKit on your device (see Subscriptions and Lifetime).</li>
<li><strong>Privacy Lock (optional, Pocketslip Pro):</strong> if you turn on Privacy Lock, iOS checks Face ID or your device passcode on your iPhone using Apple's LocalAuthentication; Pocketslip stores only your on/off setting and never sees or stores biometric data or passcodes.</li>
<li><strong>Apple Pay Shortcuts auto-capture (optional):</strong> if you set up a Shortcuts personal automation, Pocketslip gets the shop, amount, currency, card name and time of each Apple Pay tap. It saves them on your iPhone as a new receipt or with the matching receipt, so they sync with your receipts if you turn on iCloud sync. Pocketslip may also show local notifications on your device; no bank login is used.</li>
<li><strong>Email Shortcuts auto-capture (optional):</strong> if you enable an Email personal automation in Apple Shortcuts, incoming email text passed to Pocketslip runs headlessly on your iPhone to strip HTML trackers, silently drop promos and save verified receipts directly into your Pocketslip library (with optional quiet passive notifications) using zero developer servers. The recent checks list on your iPhone can show the subject lines of these emails. If your free scans for the month are used up, Pocketslip keeps the text of a receipt email on your iPhone and tries again later. If you connect Outlook, Pocketslip can also check for new receipts in the background. If you connect Gmail, Pocketslip checks for new receipts when you open the app, not while it is closed.</li>
<li><strong>Checkout Hide My Email Pass (optional):</strong> if you save your own Hide My Email alias in Checkout Pass, Pocketslip stores that alias and its QR code locally on your iPhone only and never transmits or syncs it off your device.</li>
<li><p style="margin:0"><strong>Optional on-device Outlook connection:</strong> if you choose to connect Outlook, Pocketslip connects directly from your iPhone to Microsoft Graph (Mail.Read) using Apple's system authentication session (PKCE), keeps OAuth tokens solely in iOS Keychain, sends no email data to Yuza Studios servers or external AI services, and removes stored tokens when you disconnect. Each check reads the sender, subject, date and text of up to 100 of the newest emails in your inbox from the last 30 or 90 days, whatever they are about, and picks out the receipts on your iPhone.</p> <p style="margin:.6em 0 0">For each receipt it saves from Outlook, Pocketslip keeps the receipt details and a receipt picture on your iPhone. If the same receipt is already in Pocketslip without a picture, for example because you pasted or shared it, Pocketslip adds a picture made from the matching Outlook email to that receipt. Pocketslip draws the picture from the text of the email, which can include personal details such as your name, home address, email address or the last digits of a card. It doesn't use PDFs or images attached to Outlook emails. Pictures drawn by version 1.3.2 or earlier can also show the email's sender, subject line and arrival time.</p> <p style="margin:.6em 0 0">To avoid importing the same email twice, Pocketslip keeps a one-way code made from each email it saves or skips. For a saved receipt, the code is part of the receipt details, so it syncs with them if you turn on iCloud sync. Pocketslip also keeps these codes in a list on your iPhone. Deleting a single receipt leaves its code there. Disconnecting Outlook clears its codes from the list, and Settings › Delete all receipts clears the whole list. If Outlook is still connected, the next check can then import recent receipts again, so disconnect Outlook first if you don't want that. The recent checks list on your iPhone can show Outlook subject lines.</p></li>
<li><strong>Optional on-device Gmail connection (Google Workspace / Gmail API):</strong>
  <ul>
    <li><p><strong>Data accessed:</strong> If you choose to connect Gmail, Pocketslip requests only the narrowest read-only scope (<code>https://www.googleapis.com/auth/gmail.readonly</code>) to read your connected Gmail address and search for and parse receipt-related email headers, message bodies, and attached PDF or image receipts. Pocketslip does not access or create any aggregated or anonymized Google user data.</p></li>
    <li><p><strong>Data use &amp; what is kept from your emails:</strong> Pocketslip reads Gmail headers, message bodies, HTML, attachments and message IDs in your iPhone's memory, only to find purchase receipts and pull out their details (merchant, date, amounts, currency, category, line items, order number, and return or warranty terms and deadlines) for your personal receipt library. It doesn't keep the original email, its HTML, its headers or its message ID.</p><p>For each receipt it saves, Pocketslip keeps the receipt details and a receipt picture. The details can include a short line of return or warranty wording from the email. If the email shows no purchase date, the day it arrived is saved as the purchase date.</p><p>The picture comes from the attached PDF or image. If there isn't a usable one, Pocketslip draws a picture on your iPhone with the shop, purchase date, total and the text of the email body. That text can include personal details, such as your name, home address, email address or the last digits of a card. Pocketslip doesn't add the email's sender, subject line or arrival time to the picture. The picture stays on your iPhone until you delete the receipt on that iPhone. In some cases, such as when you delete the receipt on another device, it can stay longer (see <a href="#deleting-your-data">Deleting your data</a>).</p><p>To avoid importing the same email twice, Pocketslip also keeps a one-way code made from each email it saves or skips. For a saved receipt, the code is part of the receipt details, so it syncs with them if you turn on iCloud sync. Emails it recognizes as promotions aren't saved as receipts. A list of recent checks on your iPhone shows the time and result, but no Gmail subject lines.</p></li>
    <li><p><strong>Data protection:</strong> Pocketslip connects directly from your iPhone to Google over HTTPS/TLS using Apple's system authentication session (<code>ASWebAuthenticationSession</code> with OAuth 2.0 PKCE S256) with zero Yuza Studios servers or relays. OAuth tokens are stored exclusively in the iOS Keychain (<code>AfterFirstUnlockThisDeviceOnly</code>, non-synchronizable). Receipt pictures made from Gmail emails and attachments are created on your iPhone without loading scripts, remote images or web links. They are stored under iOS data protection and left out of iCloud sync and iCloud Backup.</p></li>
    <li><p><strong>Data transfer &amp; sharing:</strong> Pocketslip does not send, sell, rent, or transfer raw, derived, or aggregated/anonymized Google user data to Yuza Studios, third parties, advertisers, or data brokers, and Yuza Studios cannot read your emails (zero developer servers; zero human reads). If you are a Pocketslip Pro user and turn on optional iCloud sync, the receipt details you save, including any short line of return or warranty wording, are synced to your own private Apple CloudKit database so they appear on your other Apple devices. Original emails, headers, Gmail IDs, OAuth tokens and receipt pictures made from Gmail are not synced. If you export or share a receipt yourself, the PDF, accountant pack or Pocketslip file can include its picture. It goes only where you send it using the iOS share sheet.</p></li>
    <li><p><strong>Deletion &amp; revocation:</strong> You can disconnect Gmail in one tap in Pocketslip at any time. Pocketslip then deletes that account's stored Keychain tokens from your iPhone and asks Google to revoke Pocketslip's access via <code>https://oauth2.googleapis.com/revoke</code>. Disconnecting doesn't delete receipts or receipt pictures you've already saved. They stay until you delete them. Deleting a receipt on the iPhone that imported it also deletes its picture. Settings › Delete all receipts removes all of them from that iPhone, and also deletes your optional iCloud copy when sync is on. Pocketslip also keeps the one-way codes in a list on your iPhone. Deleting a single receipt leaves its code there, so the same email isn't imported again. Disconnecting a Gmail account clears its codes from the list, and Settings › Delete all receipts clears the whole list. If Gmail is still connected, the next check can then import recent receipts again, so disconnect Gmail first if you don't want that.</p></li>
    <li><p><strong>Limited Use &amp; AI/ML restrictions:</strong> The use of raw or derived user data received from Workspace APIs will adhere to the Google API Services User Data Policy (<a href="https://developers.google.com/terms/api-services-user-data-policy">https://developers.google.com/terms/api-services-user-data-policy</a>), including the Limited Use requirements. Raw, derived, or aggregated/anonymized Google user data is never used for targeted advertising, lending, or creditworthiness, is never transferred to any third-party AI or ML service, and is never used to develop, improve, or train generalized AI or ML models. Where Apple's optional on-device Foundation Models is available on iOS 26+, it runs strictly on your iPhone for stateless single-user receipt extraction and never sends data off-device or trains any model.</p></li>
  </ul>
</li>
<li><strong>On-device Spotlight search:</strong> receipt details (shop, total, date, category, trip or folder name, and item names) may be indexed in iOS Spotlight on your iPhone so you can search from your Home Screen. When Privacy Lock is on, Pocketslip clears Spotlight entries so receipt details stay hidden while locked.</li>
<li><strong>Widgets (optional):</strong> Home Screen and Lock Screen widgets read a local summary stored in the shared app group container on your iPhone. When Privacy Lock is on, widgets hide spend amounts.</li>
<li><strong>Budgets, learned item categories, and reminders:</strong> monthly category budget targets, line-item category overrides you save, and your default return and exchange reminder times are stored locally in on-device preferences (UserDefaults). Reminder choices for a single receipt are saved with that receipt. You can clear learned categories or change the default reminder times at any time in Settings.</li>
</ul>
<p>Nothing is sent to any server of ours. If you back up your iPhone with iCloud Backup or a computer, iOS may include Pocketslip's data in that backup. Receipt pictures made from a connected Gmail or Outlook account are left out. You control those backups.</p>
<h2>iCloud sync (optional, Pocketslip Pro)</h2>
<p>iCloud sync is <strong>off unless you turn it on</strong>, and it's available only with Pocketslip Pro (an active subscription or Lifetime).</p>
<ul>
<li><strong>What syncs:</strong> your saved receipts with their details (such as merchant, items, date, amounts, currency, category, payment method and last card digits, return and warranty dates and reminders, return barcodes, Apple Pay tap details, any notes you add, and the receipt text), their photos and extra pages, and the names, icons and notes of your trips and folders. Pictures made from connected Gmail or Outlook emails don't sync. They stay on the iPhone that imported them.</li>
<li><strong>What doesn't sync:</strong> learned categories, your monthly budgets and your monthly free-scan count stay on each device.</li>
<li><strong>What never syncs from connected email:</strong> OAuth tokens, original emails, email headers, email message IDs and receipt pictures made from emails stay out of iCloud sync and iCloud Backup. One exception: the recent checks list, which can show Outlook subject lines, doesn't sync but can be part of a backup of your iPhone, including iCloud Backup. The saved receipt details do sync if you turn on iCloud sync, and can include a short line of return or warranty wording from the email.</li>
<li><strong>Where it goes:</strong> your <strong>own private iCloud database</strong>, through Apple's CloudKit. It's tied to the Apple Account you're signed in with, and it lets your receipts appear on your other devices signed in to the same Apple Account.</li>
<li><strong>We can't access it.</strong> Yuza Studios runs no server for sync. Data in your private iCloud database is stored by Apple for you, and we can't read, download or delete it.</li>
<li><strong>Apple's terms apply.</strong> Apple stores your iCloud data under its own iCloud terms and privacy policy (<a href="https://www.apple.com/legal/privacy/">https://www.apple.com/legal/privacy/</a>). Synced receipts and photos use your iCloud storage.</li>
<li><strong>Deletions sync too.</strong> While sync is on, receipts you delete in Pocketslip, including with <strong>Delete all receipts</strong>, are also deleted from your iCloud and your other synced devices. The exception is receipt pictures made from a connected Outlook or Gmail account (see <a href="#deleting-your-data">Deleting your data</a>).</li>
<li><strong>Turning sync off, or your Pro subscription ending,</strong> stops syncing. Nothing is deleted: the receipts on your iPhone stay there, and the copy in your iCloud stays in iCloud until you remove it. If you subscribe again and turn sync back on, Pocketslip picks up where it left off and merges your receipts.</li>
<li><strong>Removing your iCloud copy:</strong> in iOS go to <strong>Settings › [your name] › iCloud › Manage Storage</strong>, choose Pocketslip (it may be listed as Receiptly), and delete its data. (Menu names can vary slightly between iOS versions.) Deleting the app from your iPhone doesn't delete your iCloud copy.</li>
</ul>
<h2>Sharing receipts into Pocketslip (share extension)</h2>
<p>You can share a receipt to Pocketslip from other apps, for example Mail, Files, Photos or Safari. The extension accepts PDFs, images, emails, plain text and HTML. You can share up to 20 items at a time.</p>
<ul>
<li>The extension reads what you share <strong>on your device</strong>. It passes it to the Pocketslip app through a private shared folder on your iPhone that only Pocketslip and its extension can use.</li>
<li>After Pocketslip imports the receipt, it deletes that hand-off copy.
<ul>
<li>If an import fails, or you've reached your monthly scan limit, the copy stays in the folder so Pocketslip can try again later.</li>
<li>The copy is also deleted when you delete the receipt.</li>
</ul></li>
<li><strong>Pocketslip does not open web links.</strong> If you share a web address, Pocketslip does not download it. It asks you to share the receipt itself, its PDF or a screenshot.</li>
<li>Emails and documents can include personal details, such as your name, address or the last digits of a card number. These details stay on your device with the saved receipt, and in your own private iCloud if you turn on iCloud sync.</li>
</ul>
<h2>Camera, photos and clipboard</h2>
<ul>
<li><strong>Camera:</strong> Pocketslip asks for camera access only so you can photograph receipts, scan documents or use Receipt X-Ray on your device.</li>
<li><strong>Photos:</strong> Pocketslip reads only the photos you select, or — when you opt into Camera Roll rescue — scans the date range or library you choose on your device (including photos fetched directly from your own iCloud Photos if you turn on Include iCloud Photos) to find unlogged receipts without editing or uploading them.</li>
<li>You can turn off either permission at any time in iOS <strong>Settings › Pocketslip</strong>. You can still add receipts in other ways.</li>
<li>Pocketslip reads the clipboard only when you choose <strong>Paste</strong>.</li>
</ul>
<h2>Exports</h2>
<p>You can export receipts as a CSV file, a PDF, an accountant pack, a Pocketslip file or a backup file. Exports are created on your device and go only where you send them with the iOS share sheet. Once you share an export, whoever receives it handles it under their own terms. When you delete receipts, Pocketslip deletes its temporary CSV receipt lists, summary PDFs, single-receipt PDFs and Pocketslip files. Other temporary files, such as line-item lists, accountant packs and trip reports, can stay on your iPhone until iOS removes them.</p>
<h2>Subscriptions and Lifetime (Pocketslip Pro)</h2>
<p>Pocketslip is free to use with a monthly scan limit. <strong>Pocketslip Pro</strong> removes the limit and is sold through Apple's App Store in-app purchase system (StoreKit) in three options:</p>
<ul>
<li><strong>Monthly</strong>, an optional, auto-renewing subscription renewing every month. Apple may offer a reduced price for the first month, or a one-week free trial on some offers.</li>
<li><strong>Annual</strong>, an optional, auto-renewing subscription renewing every year.</li>
<li><strong>Lifetime</strong>, a one-time non-consumable purchase (no subscription and no automatic renewal).</li>
</ul>
<p>The price is shown in the app and on the App Store, in your local currency, before you buy.</p>
<ul>
<li><strong>Apple processes the payment.</strong> Apple handles your payment method, billing, receipts, renewals and refunds under its own terms and privacy policy. We never receive your card number, billing address or other payment information.</li>
<li><strong>Renewal and cancellation.</strong> A subscription renews automatically, and your Apple Account is charged, unless you cancel at least 24 hours before the end of the current period.
<ul>
<li>You can manage or cancel it at any time in <strong>Settings › [your name] › Subscriptions</strong> on your iPhone, or in your Apple Account settings in the App Store.</li>
<li>If you cancel, Pro stays active until the end of the period you've paid for.</li>
<li>If you cancel during a free trial, you won't be charged.</li>
</ul></li>
<li><strong>How your subscription is checked.</strong> Pocketslip asks Apple's StoreKit on your device whether your Apple Account has an active subscription. Apple signs this information, and Pocketslip checks it <strong>on your device</strong>. We run no server that checks purchases.</li>
<li><strong>Restore Purchases</strong> asks Apple to re-sync your purchases.</li>
<li><strong>What goes over the network.</strong> To show prices, and to complete, restore or check a purchase, iOS's App Store system talks to Apple's servers. That connection is between your device and Apple. We only receive the grouped sales and App Store reports Apple gives all developers, including totals for visits and downloads from our own App Store links. These don't identify you.</li>
<li><strong>Family Sharing.</strong> Pocketslip Pro subscriptions and Lifetime purchases are not shared through Family Sharing.</li>
<li><strong>Refunds</strong> are handled by Apple at reportaproblem.apple.com (<a href="https://reportaproblem.apple.com/">https://reportaproblem.apple.com/</a>).</li>
</ul>
<p>Apple's standard Terms of Use (EULA) apply: <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">https://www.apple.com/legal/internet-services/itunes/dev/stdeula/</a></p>
<h2>Network, SDKs and tracking</h2>
<ul>
<li>Pocketslip sends no receipts, images, text, categories, usage or other data to us or to any server we operate. If you turn on iCloud sync, your receipts and images go only to your own private iCloud (see iCloud sync). Receipt pictures made from a connected Gmail or Outlook account aren't synced. If you connect an optional Gmail or Outlook account, your iPhone communicates directly with Google or Microsoft under their respective privacy policies, with zero Yuza Studios servers in between.</li>
<li>Pocketslip includes <strong>no analytics, advertising, crash-reporting or other third-party SDKs</strong>.</li>
<li>Pocketslip <strong>does not track you</strong> across apps or websites, and it doesn't use the advertising identifier.</li>
<li>If you choose to share analytics with app developers in iOS <strong>Settings › Privacy &amp; Security › Analytics &amp; Improvements</strong>, Apple may give us crash and usage statistics. Apple controls this, and the statistics don't identify you to us.</li>
</ul>
<h2>Ratings</h2>
<p>Pocketslip may show Apple's standard in-app rating prompt (StoreKit). Apple runs that prompt. We don't receive your rating or any personal data through it. The Write a review link in Settings opens Pocketslip's page in the App Store, where Apple handles your review under its own terms, and Pocketslip sends us no data when you use it.</p>
<h2 id="deleting-your-data" style="scroll-margin-top:6rem">Deleting your data</h2>
<p>Your data is on your iPhone (and, if you turn on sync, in your own iCloud), so you control it:</p>
<ul>
<li><strong>Delete receipts</strong> in the app. This removes the saved receipt, its images and any hand-off copy from the device you're using.</li>
<li><strong>Settings › Delete all receipts</strong> removes every saved receipt and image, the learned categories, your monthly budgets, and the temporary export files listed under Exports from this iPhone. Trips and folders, with their names and notes, stay until you delete them. If iCloud sync is on, it also removes those receipts and their synced images from your iCloud and your other synced devices. Pictures made from a connected Outlook or Gmail account can stay on another iPhone that imported them. If that iPhone has no receipts left, delete the Pocketslip app from it to remove them. This can't be undone. Your settings, a saved Hide My Email alias, emails from Shortcuts that are still waiting, and connected email accounts stay as well. If an email account is still connected, the next check can import recent receipts again.</li>
<li>If you use iCloud sync and delete a receipt on another device, the iPhone that imported it from email can keep that receipt's picture. To remove it, use Settings › Delete all receipts on that iPhone, or delete the Pocketslip app from it.</li>
<li><strong>Settings › Forget learned categories</strong> clears only the learned categories.</li>
<li><strong>Deleting the app</strong> removes its receipts, pictures and settings from your iPhone, but not any copy in your iCloud. iOS can keep the sign-in of a connected email account, so disconnect the account in Pocketslip before you delete the app. You can also remove Pocketslip's access in the settings of that email account.</li>
<li><strong>Your iCloud copy:</strong> see "Removing your iCloud copy" under iCloud sync.</li>
</ul>
<p>While iCloud sync is on, deleting receipts in the app also deletes them from iCloud and your other synced devices, except for the email receipt pictures described above.</p>
<p>Deleting receipts doesn't reset your monthly free-scan count, which also stays on your device.</p>
<h2>Children</h2>
<p>Pocketslip is designed for adults keeping track of their purchases. It is not directed at children. We don't knowingly collect personal information from anyone, including children.</p>
<h2>Your privacy rights</h2>
<p>Depending on where you live, privacy laws such as the EU and UK GDPR, California's CCPA/CPRA, Canada's PIPEDA and Hong Kong's PDPO may give you rights over personal data a business holds about you.</p>
<p>Pocketslip sends no personal data to us, so we hold none about you to access, correct, delete or transfer. If you use iCloud sync, that copy is held by Apple in your own iCloud account, not by us. You can see and delete everything on your device and in your iCloud using the steps above. We do not sell or share personal information.</p>
<p>If you have a privacy question, email <a href="mailto:support@yuzastudios.com">support@yuzastudios.com</a>.</p>
<h2>Changes to this policy</h2>
<p>If we change how Pocketslip handles data, we'll update this policy and its effective date before the change ships, and update the App Store privacy label.</p>
<h2>Contact</h2>
<p>Email us at <a href="mailto:support@yuzastudios.com">support@yuzastudios.com</a>. See also <a href="/pocketslip/support/">/pocketslip/support/</a>.</p>
