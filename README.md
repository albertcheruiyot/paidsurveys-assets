# PaidSurveys assets

Public images used in PaidSurveys push and local notifications (1024×512, 2:1).

Served through jsDelivr, pinned to a tag so the CDN can cache them forever:

```
https://cdn.jsdelivr.net/gh/albertcheruiyot/paidsurveys-assets@v1/notifications/<name>.png
```

| File | Used for |
|------|----------|
| `welcome_bonus.png` | Pre-sign-up reminders, welcome-test reminder |
| `earn_surveys.png` | Pre-sign-up "earning opportunity" reminder |
| `high_paying.png` | High-paying survey alert |
| `streak.png` | Streak reminder |
| `winback.png` | Win-back (3/7/14 days) |
| `referral.png` | Referral joined / qualified |
| `credited.png` | Survey credited |

The `$5` welcome bonus and `$2` referral amounts are drawn into the images. If they change, regenerate:

```
pip install pillow
python tools/make_images.py <path to app/src/main/res/font> notifications
```

then commit, push, create a new tag (`v2`), and update the image base URL in the app and functions.
Never edit an image in place under an existing tag: CDNs and phones cache tagged files.
