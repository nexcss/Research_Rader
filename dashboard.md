\<\!-- Dashboard | Retro Style \[Interactive\] \- Verified \--\>  
\<\!DOCTYPE html\>\<html lang="en"\>\<head\>  
\<meta charset="utf-8"\>  
\<meta content="width=device-width, initial-scale=1.0" name="viewport"\>  
\<title\>ResearchRadar | Dashboard\</title\>  
\<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"\>\</script\>  
\<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..900\&amp;family=Plus+Jakarta+Sans:wght@400..800\&amp;family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@100..900\&amp;family=Space+Grotesk:wght@100..900\&amp;display=swap" rel="stylesheet"\>  
\<script id="tailwind-config"\>  
        tailwind.config \= {  
            darkMode: "class",  
            theme: {  
                extend: {  
                    "colors": {  
                        "on-primary-container": "\#848484",  
                        "primary-fixed": "\#e2e2e2",  
                        "on-primary-fixed": "\#1b1b1b",  
                        "on-error-container": "\#93000a",  
                        "on-secondary": "\#ffffff",  
                        "secondary-fixed": "\#e2e2e2",  
                        "on-secondary-fixed-variant": "\#454747",  
                        "error": "\#ba1a1a",  
                        "error-container": "\#ffdad6",  
                        "surface-container-lowest": "\#ffffff",  
                        "surface-main": "\#FFFFFF",  
                        "surface-tint": "\#5e5e5e",  
                        "on-primary": "\#ffffff",  
                        "primary": "\#000000",  
                        "inverse-surface": "\#303030",  
                        "on-primary-fixed-variant": "\#474747",  
                        "on-secondary-fixed": "\#1a1c1c",  
                        "ink-primary": "\#000000",  
                        "outline-variant": "\#cfc4c5",  
                        "shadow-solid": "\#000000",  
                        "outline": "\#7e7576",  
                        "background": "\#f9f9f9",  
                        "secondary": "\#5d5f5f",  
                        "secondary-container": "\#dfe0e0",  
                        "on-surface": "\#1b1b1b",  
                        "surface-bright": "\#f9f9f9",  
                        "tertiary-fixed-dim": "\#c6c6c6",  
                        "on-background": "\#1b1b1b",  
                        "on-tertiary-fixed-variant": "\#474747",  
                        "on-surface-variant": "\#4c4546",  
                        "on-error": "\#ffffff",  
                        "secondary-fixed-dim": "\#c6c6c7",  
                        "surface": "\#f9f9f9",  
                        "surface-dim": "\#dadada",  
                        "inverse-on-surface": "\#f1f1f1",  
                        "tertiary-fixed": "\#e2e2e2",  
                        "surface-container-highest": "\#e2e2e2",  
                        "on-secondary-container": "\#616363",  
                        "surface-container-high": "\#e8e8e8",  
                        "primary-fixed-dim": "\#c6c6c6",  
                        "surface-container": "\#eeeeee",  
                        "tertiary-container": "\#1b1b1b",  
                        "ink-inverse": "\#FFFFFF",  
                        "on-tertiary-fixed": "\#1b1b1b",  
                        "surface-container-low": "\#f3f3f3",  
                        "primary-container": "\#1b1b1b",  
                        "on-tertiary-container": "\#848484",  
                        "inverse-primary": "\#c6c6c6",  
                        "border-heavy": "\#000000",  
                        "surface-variant": "\#e2e2e2",  
                        "tertiary": "\#000000",  
                        "on-tertiary": "\#ffffff"  
                    },  
                    "borderRadius": {  
                        "DEFAULT": "0px",  
                        "lg": "0px",  
                        "xl": "0px",  
                        "full": "9999px"  
                    },  
                    "spacing": {  
                        "unit": "4px",  
                        "shadow-md": "4px",  
                        "border-thin": "2px",  
                        "gutter": "24px",  
                        "border-thick": "4px",  
                        "margin-page": "32px",  
                        "shadow-lg": "8px",  
                        "shadow-sm": "2px"  
                    },  
                    "fontFamily": {  
                        "display-hero": \["Space Grotesk"\],  
                        "headline-lg": \["Space Grotesk"\],  
                        "headline-md": \["Space Grotesk"\],  
                        "body-md": \["Plus Jakarta Sans"\],  
                        "label-sm": \["Plus Jakarta Sans"\],  
                        "body-lg": \["Plus Jakarta Sans"\]  
                    },  
                    "fontSize": {  
                        "display-hero": \["120px", {"lineHeight": "0.8", "letterSpacing": "-0.05em", "fontWeight": "900"}\],  
                        "headline-lg": \["72px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                        "headline-md": \["32px", {"lineHeight": "1.1", "letterSpacing": "-0.01em", "fontWeight": "900"}\],  
                        "body-md": \["16px", {"lineHeight": "1.5", "fontWeight": "700"}\],  
                        "label-sm": \["12px", {"lineHeight": "1.0", "letterSpacing": "0.1em", "fontWeight": "900"}\],  
                        "body-lg": \["18px", {"lineHeight": "1.5", "fontWeight": "700"}\]  
                    }  
                },  
            },  
        }  
    \</script\>  
\<style\>  
        .material-symbols-outlined {  
            font-variation-settings: 'FILL' 0, 'wght' 700, 'GRAD' 0, 'opsz' 48;  
            vertical-align: middle;  
        }  
        body {  
            background-color: \#f9f9f9;  
            color: \#000000;  
        }  
        .neo-shadow-lg {  
            box-shadow: 8px 8px 0px 0px \#000000;  
        }  
        .neo-shadow-md {  
            box-shadow: 4px 4px 0px 0px \#000000;  
        }  
        .neo-shadow-sm {  
            box-shadow: 2px 2px 0px 0px \#000000;  
        }  
        .neo-border-thick {  
            border: 4px solid \#000000;  
        }  
        .neo-border-thin {  
            border: 2px solid \#000000;  
        }  
        .btn-press:active {  
            transform: translate(4px, 4px);  
            box-shadow: none;  
        }  
        .no-round {  
            border-radius: 0px \!important;  
        }  
    \</style\>  
\<style\>  
  /\* Custom Scrollbar for Chrome, Safari and newer Edge \*/  
  ::-webkit-scrollbar {  
    width: 16px;  
    height: 16px;  
  }

  ::-webkit-scrollbar-track {  
    background: \#ffffff;  
    border: 4px solid \#000000;  
  }

  ::-webkit-scrollbar-thumb {  
    background: \#000000;  
    border: 0px;  
  }

  ::-webkit-scrollbar-thumb:hover {  
    background: \#333333;  
  }

  /\* Firefox support \*/  
  \* {  
    scrollbar-width: auto;  
    scrollbar-color: \#000000 \#ffffff;  
  }

  /\* Ensure scrolling is enabled \*/  
  html, body {  
    overflow: auto \!important;  
  }  
\</style\>\</head\>  
\<body class="font-body-md text-body-md antialiased"\>  
\<\!-- Wrapper for Sidebar \+ Main Content \--\>  
\<div class="flex min-h-screen"\>  
\<\!-- SideNavBar \--\>  
\<aside class="hidden md:flex flex-col h-screen w-64 bg-surface border-r-4 border-black fixed left-0 top-0 z-40 p-gutter gap-4 shadow-\[8px\_0\_0\_0\_\#000000\]"\>  
\<div class="mb-8"\>  
\<a href="{{DATA:SCREEN:SCREEN\_24}}"\>\<h1 class="font-headline-md text-headline-md font-black text-ink-primary leading-none"\>ResearchRadar\</h1\>\</a\>  
\<p class="font-label-sm text-label-sm mt-2 opacity-70"\>AI/ML TRACKER\</p\>  
\</div\>  
\<nav class="flex flex-col gap-2 flex-grow"\>  
\<\!-- Dashboard Active \--\>  
\<a class="bg-primary text-on-primary border-2 border-black p-3 flex items-center gap-3 no-round transition-all active:translate-x-1 active:translate-y-1 active:shadow-none" href="{{DATA:SCREEN:SCREEN\_55}}"\>  
\<span class="material-symbols-outlined"\>dashboard\</span\>  
\<span class="font-body-md"\>Dashboard\</span\>  
\</a\>  
\<a class="text-ink-primary hover:bg-secondary-container p-3 flex items-center gap-3 no-round transition-all hover:translate-x-1 hover:translate-y-1" href="{{DATA:SCREEN:SCREEN\_47}}"\>  
\<span class="material-symbols-outlined"\>description\</span\>  
\<span class="font-body-md"\>Papers\</span\>  
\</a\>  
\<a class="text-ink-primary hover:bg-secondary-container p-3 flex items-center gap-3 no-round transition-all hover:translate-x-1 hover:translate-y-1" href="{{DATA:SCREEN:SCREEN\_39}}"\>  
\<span class="material-symbols-outlined"\>search\</span\>  
\<span class="font-body-md"\>Search\</span\>  
\</a\>  
\<a class="text-ink-primary hover:bg-secondary-container p-3 flex items-center gap-3 no-round transition-all hover:translate-x-1 hover:translate-y-1" href="{{DATA:SCREEN:SCREEN\_48}}"\>  
\<span class="material-symbols-outlined"\>chat\_bubble\</span\>  
\<span class="font-body-md"\>Ask a Paper\</span\>  
\</a\>  
\<a class="text-ink-primary hover:bg-secondary-container p-3 flex items-center gap-3 no-round transition-all hover:translate-x-1 hover:translate-y-1" href="{{DATA:SCREEN:SCREEN\_59}}"\>  
\<span class="material-symbols-outlined"\>account\_tree\</span\>  
\<span class="font-body-md"\>Pipeline\</span\>  
\</a\>  
\<a class="text-ink-primary hover:bg-secondary-container p-3 flex items-center gap-3 no-round transition-all hover:translate-x-1 hover:translate-y-1" href="{{DATA:SCREEN:SCREEN\_45}}"\>  
\<span class="material-symbols-outlined"\>query\_stats\</span\>  
\<span class="font-body-md"\>Queries\</span\>  
\</a\>  
\</nav\>  
\<div class="mt-auto"\>  
\<a class="block w-full" href="{{DATA:SCREEN:SCREEN\_15}}"\>\<button class="w-full bg-primary text-on-primary font-black py-4 neo-border-thick neo-shadow-md btn-press no-round uppercase tracking-tighter"\>New Analysis\</button\>\</a\>  
\</div\>  
\</aside\>  
\<\!-- Main Content Area \--\>  
\<main class="flex-grow md:ml-64 flex flex-col min-h-screen"\>  
\<\!-- TopAppBar \--\>  
\<header class="w-full bg-surface border-b-4 border-black flex items-center justify-between px-gutter py-4 sticky top-0 z-30 shadow-\[0\_4px\_0\_0\_\#000000\]"\>  
\<div class="md:hidden"\>  
\<a href="{{DATA:SCREEN:SCREEN\_28}}"\>\<h2 class="font-headline-md text-\[24px\] font-black uppercase"\>ResearchRadar\</h2\>\</a\>  
\</div\>  
\<div class="hidden md:block"\>  
\<span class="font-label-sm text-ink-primary opacity-50 uppercase tracking-\[0.2em\]"\>Dashboard / Overview\</span\>  
\</div\>  
\<div class="flex items-center gap-6"\>  
\<div class="relative hidden sm:block"\>  
\<input class="bg-white neo-border-thin focus:neo-shadow-md outline-none px-4 py-2 w-64 no-round" placeholder="Global search..." type="text"\>  
\</div\>  
\<div class="flex items-center gap-4"\>  
\<button class="material-symbols-outlined p-2 hover:bg-secondary-container transition-colors"\>notifications\</button\>  
\<button class="material-symbols-outlined p-2 hover:bg-secondary-container transition-colors"\>settings\</button\>  
\<div class="w-10 h-10 neo-border-thick bg-secondary-container overflow-hidden"\>  
\<img class="w-full h-full object-cover" data-alt="A portrait of a minimalist digital avatar, clean black and white lines, stark composition against a solid grey background, high contrast neo-brutalist style." src="https://lh3.googleusercontent.com/aida-public/AB6AXuDH1HGEYC-Dustz\_MDlrwW0GDNLJshAlRPR9J4uQ\_ywwh5WLInqIKuZtIDONrsUBXY7wFmcnCScklkidkq8WLCGnkFs7b8gRsYbgdZ1gWsFxGWDJ5R2RB6GFvUdLXcpHID5IWsvmkLDQf-lWC\_ZpHMD-N-iJ8qL5fz0eIPvAWHLaKSGRZOTNM0p8zN26g29OYyefA4GJDMJc0ntgySoCA7cSegErtYkwNiPFtF5GPHYjb-JU98\_X79Q"\>  
\</div\>  
\</div\>  
\</div\>  
\</header\>  
\<\!-- Dashboard Content \--\>  
\<div class="p-8 space-y-8 max-w-7xl mx-auto w-full"\>  
\<\!-- Page Title \--\>  
\<div class="flex justify-between items-end border-b-4 border-black pb-4"\>  
\<h2 class="font-headline-lg-mobile md:font-headline-lg text-headline-lg font-black uppercase leading-none"\>SYSTEM.OVERVIEW\</h2\>  
\<span class="font-label-sm"\>v4.2.0 \- LIVE\_FEED\</span\>  
\</div\>  
\<\!-- 4 Large Metric Cards \--\>  
\<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-gutter"\>  
\<div class="bg-white neo-border-thick neo-shadow-lg p-6 flex flex-col gap-2"\>  
\<span class="font-label-sm uppercase opacity-60"\>Total Papers\</span\>  
\<span class="font-display-hero text-\[64px\] font-black leading-none"\>30\</span\>  
\<div class="mt-4 border-t-2 border-black pt-2 flex justify-between items-center"\>  
\<span class="text-\[12px\] font-black"\>+12% vs last month\</span\>  
\<span class="material-symbols-outlined text-\[16px\]"\>trending\_up\</span\>  
\</div\>  
\</div\>  
\<div class="bg-white neo-border-thick neo-shadow-lg p-6 flex flex-col gap-2"\>  
\<span class="font-label-sm uppercase opacity-60"\>Summarized\</span\>  
\<span class="font-display-hero text-\[64px\] font-black leading-none"\>4\</span\>  
\<div class="mt-4 border-t-2 border-black pt-2 flex justify-between items-center"\>  
\<span class="text-\[12px\] font-black"\>7.5 Ratio\</span\>  
\<span class="material-symbols-outlined text-\[16px\]"\>equalizer\</span\>  
\</div\>  
\</div\>  
\<div class="bg-white neo-border-thick neo-shadow-lg p-6 flex flex-col gap-2"\>  
\<span class="font-label-sm uppercase opacity-60"\>This Week\</span\>  
\<span class="font-display-hero text-\[64px\] font-black leading-none"\>0\</span\>  
\<div class="mt-4 border-t-2 border-black pt-2 flex justify-between items-center"\>  
\<span class="text-\[12px\] font-black"\>Awaiting feed\</span\>  
\<span class="material-symbols-outlined text-\[16px\]"\>schedule\</span\>  
\</div\>  
\</div\>  
\<div class="bg-primary text-white neo-border-thick neo-shadow-lg p-6 flex flex-col items-center justify-center gap-2"\>  
\<span class="font-label-sm uppercase text-on-primary opacity-60"\>System Health\</span\>  
\<span class="material-symbols-outlined text-\[80px\]"\>check\_circle\</span\>  
\<span class="font-body-md font-black uppercase tracking-widest mt-2"\>Nominal\</span\>  
\</div\>  
\</div\>  
\<\!-- Bento Row 1: AI Usage & Ingestion Chart \--\>  
\<div class="grid grid-cols-1 lg:grid-cols-3 gap-gutter"\>  
\<\!-- AI Usage Progress Bar \--\>  
\<div class="lg:col-span-1 bg-white neo-border-thick neo-shadow-lg p-8 space-y-6"\>  
\<div class="border-b-2 border-black pb-2"\>  
\<h3 class="font-headline-md text-\[24px\] uppercase"\>AI Usage This Month\</h3\>  
\</div\>  
\<div class="space-y-2"\>  
\<div class="flex justify-between font-black uppercase text-\[14px\]"\>  
\<span class=""\>Computation Power\</span\>  
\<span class=""\>68%\</span\>  
\</div\>  
\<div class="w-full h-8 neo-border-thin bg-white overflow-hidden"\>  
\<div class="bg-black h-full w-\[68%\]"\>\</div\>  
\</div\>  
\</div\>  
\<div class="space-y-2"\>  
\<div class="flex justify-between font-black uppercase text-\[14px\]"\>  
\<span class=""\>Token Quota\</span\>  
\<span class=""\>42%\</span\>  
\</div\>  
\<div class="w-full h-8 neo-border-thin bg-white overflow-hidden"\>  
\<div class="bg-black h-full w-\[42%\]"\>\</div\>  
\</div\>  
\</div\>  
\<p class="text-\[12px\] opacity-60 leading-tight"\>Next reset in 12 days. System performance optimized for current load capacity.\</p\>  
\</div\>  
\<\!-- Paper Ingestion Line Chart (Mockup with SVG) \--\>  
\<div class="lg:col-span-2 bg-white neo-border-thick neo-shadow-lg p-8 relative min-h-\[300px\] flex flex-col"\>  
\<div class="border-b-2 border-black pb-2 mb-6 flex justify-between items-center"\>  
\<h3 class="font-headline-md text-\[24px\] uppercase"\>Paper Ingestion (14 Days)\</h3\>  
\<span class="font-label-sm bg-black text-white px-2 py-1"\>REALTIME\_LOG\</span\>  
\</div\>  
\<\!-- Chart Area \--\>  
\<div class="flex-grow flex items-end gap-1 w-full pb-6"\>  
\<svg class="w-full h-48 overflow-visible" preserveAspectRatio="none" viewBox="0 0 1000 200"\>  
\<path d="M 0 180 L 80 150 L 160 170 L 240 100 L 320 120 L 400 40 L 480 80 L 560 60 L 640 140 L 720 110 L 800 160 L 880 30 L 960 50 L 1000 70" fill="none" stroke="black" stroke-linejoin="miter" stroke-width="6"\>\</path\>  
\<\!-- Vertical Grid Lines \--\>  
\<line stroke="black" stroke-dasharray="4" stroke-width="1" x1="0" x2="0" y1="0" y2="200"\>\</line\>  
\<line stroke="black" stroke-dasharray="4" stroke-width="1" x1="200" x2="200" y1="0" y2="200"\>\</line\>  
\<line stroke="black" stroke-dasharray="4" stroke-width="1" x1="400" x2="400" y1="0" y2="200"\>\</line\>  
\<line stroke="black" stroke-dasharray="4" stroke-width="1" x1="600" x2="600" y1="0" y2="200"\>\</line\>  
\<line stroke="black" stroke-dasharray="4" stroke-width="1" x1="800" x2="800" y1="0" y2="200"\>\</line\>  
\<line stroke="black" stroke-dasharray="4" stroke-width="1" x1="1000" x2="1000" y1="0" y2="200"\>\</line\>  
\</svg\>  
\</div\>  
\<div class="grid grid-cols-7 w-full text-\[10px\] font-black text-center border-t-2 border-black pt-2"\>  
\<span class=""\>MON\</span\>  
\<span class=""\>TUE\</span\>  
\<span class=""\>WED\</span\>  
\<span class=""\>THU\</span\>  
\<span class=""\>FRI\</span\>  
\<span class=""\>SAT\</span\>  
\<span class=""\>SUN\</span\>  
\</div\>  
\</div\>  
\</div\>  
\<\!-- Bento Row 2: Top Categories List \--\>  
\<div class="grid grid-cols-1 lg:grid-cols-2 gap-gutter"\>  
\<\!-- Top Categories \--\>  
\<div class="bg-white neo-border-thick neo-shadow-lg p-8"\>  
\<div class="border-b-2 border-black pb-2 mb-6"\>  
\<h3 class="font-headline-md text-\[24px\] uppercase"\>Top Categories\</h3\>  
\</div\>  
\<ul class="space-y-4"\>  
\<li class="p-4 neo-border-thin neo-shadow-sm flex flex-col gap-2 transition-all hover:bg-secondary-container"\>  
\<div class="flex justify-between font-black uppercase"\>  
\<span class=""\>Large Language Models\</span\>  
\<span class=""\>82%\</span\>  
\</div\>  
\<div class="w-full h-4 bg-white neo-border-thin overflow-hidden"\>  
\<div class="bg-black h-full w-\[82%\]"\>\</div\>  
\</div\>  
\</li\>  
\<li class="p-4 neo-border-thin neo-shadow-sm flex flex-col gap-2 transition-all hover:bg-secondary-container"\>  
\<div class="flex justify-between font-black uppercase"\>  
\<span class=""\>Computer Vision\</span\>  
\<span class=""\>45%\</span\>  
\</div\>  
\<div class="w-full h-4 bg-white neo-border-thin overflow-hidden"\>  
\<div class="bg-black h-full w-\[45%\]"\>\</div\>  
\</div\>  
\</li\>  
\<li class="p-4 neo-border-thin neo-shadow-sm flex flex-col gap-2 transition-all hover:bg-secondary-container"\>  
\<div class="flex justify-between font-black uppercase"\>  
\<span class=""\>Reinforcement Learning\</span\>  
\<span class=""\>28%\</span\>  
\</div\>  
\<div class="w-full h-4 bg-white neo-border-thin overflow-hidden"\>  
\<div class="bg-black h-full w-\[28%\]"\>\</div\>  
\</div\>  
\</li\>  
\<li class="p-4 neo-border-thin neo-shadow-sm flex flex-col gap-2 transition-all hover:bg-secondary-container"\>  
\<div class="flex justify-between font-black uppercase"\>  
\<span class=""\>Graph Neural Networks\</span\>  
\<span class=""\>15%\</span\>  
\</div\>  
\<div class="w-full h-4 bg-white neo-border-thin overflow-hidden"\>  
\<div class="bg-black h-full w-\[15%\]"\>\</div\>  
\</div\>  
\</li\>  
\</ul\>  
\</div\>  
\<\!-- Decorative / Atmospheric Area \--\>  
\<div class="relative overflow-hidden bg-black text-white neo-border-thick neo-shadow-lg flex flex-col items-center justify-center p-8 text-center gap-4"\>  
\<div class="absolute inset-0 opacity-20 pointer-events-none overflow-hidden"\>  
\<\!-- Matrix-like rain effect or similar could go here as static texture \--\>  
\<div class="grid grid-cols-12 gap-2 p-2 h-full"\>  
\<div class="border border-white/20 h-full"\>\</div\>  
\<div class="border border-white/20 h-full"\>\</div\>  
\<div class="border border-white/20 h-full"\>\</div\>  
\<div class="border border-white/20 h-full"\>\</div\>  
\<div class="border border-white/20 h-full"\>\</div\>  
\<div class="border border-white/20 h-full"\>\</div\>  
\<div class="border border-white/20 h-full"\>\</div\>  
\<div class="border border-white/20 h-full"\>\</div\>  
\<div class="border border-white/20 h-full"\>\</div\>  
\<div class="border border-white/20 h-full"\>\</div\>  
\<div class="border border-white/20 h-full"\>\</div\>  
\<div class="border border-white/20 h-full"\>\</div\>  
\</div\>  
\</div\>  
\<span class="material-symbols-outlined text-\[64px\]" style="font-variation-settings: 'FILL' 1;"\>terminal\</span\>  
\<h4 class="font-headline-md uppercase"\>Core Processor Active\</h4\>  
\<p class="max-w-xs font-body-md"\>The ResearchRadar neural core is scanning 4,200+ preprint servers globally. New data packets incoming in 04m 22s.\</p\>  
\<button class="mt-4 px-8 py-3 bg-white text-black font-black uppercase neo-border-thick neo-shadow-sm btn-press transition-all"\>  
                            View Logs  
                        \</button\>  
\</div\>  
\</div\>  
\<\!-- Footer Log \--\>  
\<div class="w-full p-4 neo-border-thick bg-surface-container-high flex flex-wrap gap-8 items-center font-label-sm overflow-x-auto whitespace-nowrap"\>  
\<div class="flex items-center gap-2"\>\<span class="w-2 h-2 bg-green-500"\>\</span\> ENGINE\_OK\</div\>  
\<div class="flex items-center gap-2 text-ink-primary opacity-50"\>\<span class="material-symbols-outlined text-\[14px\]"\>sensors\</span\> 412\_NODES\_LIVE\</div\>  
\<div class="flex items-center gap-2 text-ink-primary opacity-50"\>\<span class="material-symbols-outlined text-\[14px\]"\>storage\</span\> 1.4TB\_INDEXED\</div\>  
\<div class="ml-auto flex items-center gap-4"\>  
\<span class=""\>STAY AGGRESSIVE.\</span\>  
\<span class="font-black"\>RESEARCH RADAR v4.2 © 2024\</span\>  
\</div\>  
\</div\>  
\</div\>  
\</main\>  
\</div\>  
\<\!-- Mobile Navigation Shell \--\>  
\<nav class="md:hidden fixed bottom-0 left-0 w-full bg-surface border-t-4 border-black grid grid-cols-5 z-50"\>  
\<a class="flex flex-col items-center py-3 border-r-2 border-black bg-primary text-white" href="{{DATA:SCREEN:SCREEN\_55}}"\>  
\<span class="material-symbols-outlined"\>dashboard\</span\>  
\<span class="text-\[10px\] font-black uppercase mt-1"\>Home\</span\>  
\</a\>  
\<a class="flex flex-col items-center py-3 border-r-2 border-black" href="{{DATA:SCREEN:SCREEN\_47}}"\>  
\<span class="material-symbols-outlined"\>description\</span\>  
\<span class="text-\[10px\] font-black uppercase mt-1"\>Papers\</span\>  
\</a\>  
\<a class="flex flex-col items-center py-3 border-r-2 border-black" href="{{DATA:SCREEN:SCREEN\_39}}"\>  
\<span class="material-symbols-outlined"\>search\</span\>  
\<span class="text-\[10px\] font-black uppercase mt-1"\>Find\</span\>  
\</a\>  
\<a class="flex flex-col items-center py-3 border-r-2 border-black" href="{{DATA:SCREEN:SCREEN\_48}}"\>  
\<span class="material-symbols-outlined"\>chat\_bubble\</span\>  
\<span class="text-\[10px\] font-black uppercase mt-1"\>Ask\</span\>  
\</a\>  
\<a class="flex flex-col items-center py-3" href="{{DATA:SCREEN:SCREEN\_59}}"\>  
\<span class="material-symbols-outlined"\>query\_stats\</span\>  
\<span class="text-\[10px\] font-black uppercase mt-1"\>Queries\</span\>  
\</a\>  
\</nav\>  
\<script\>  
        // Simple micro-interaction for cards  
        document.querySelectorAll('.neo-shadow-lg').forEach(card \=\> {  
            card.addEventListener('mouseenter', () \=\> {  
                card.style.transform \= 'translate(-2px, \-2px)';  
                card.style.boxShadow \= '10px 10px 0px 0px \#000000';  
            });  
            card.addEventListener('mouseleave', () \=\> {  
                card.style.transform \= 'translate(0px, 0px)';  
                card.style.boxShadow \= '8px 8px 0px 0px \#000000';  
            });  
        });  
    \</script\>

\</body\>\</html\>

\<\!-- Search | Retro Style \[Interactive\] \- Verified \--\>  
\<\!DOCTYPE html\>\<html class="light" lang="en"\>\<head\>  
\<meta charset="utf-8"\>  
\<meta content="width=device-width, initial-scale=1.0" name="viewport"\>  
\<title\>ResearchRadar | Search Papers\</title\>  
\<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"\>\</script\>  
\<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700\&amp;family=Plus+Jakarta+Sans:wght@400..800\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<script id="tailwind-config"\>  
      tailwind.config \= {  
        darkMode: "class",  
        theme: {  
          extend: {  
            "colors": {  
                    "on-surface": "\#1b1b1b",  
                    "on-secondary": "\#ffffff",  
                    "secondary-fixed": "\#e2e2e2",  
                    "primary-container": "\#1b1b1b",  
                    "outline-variant": "\#cfc4c5",  
                    "background": "\#f9f9f9",  
                    "secondary-container": "\#dfe0e0",  
                    "on-background": "\#1b1b1b",  
                    "on-error": "\#ffffff",  
                    "ink-inverse": "\#FFFFFF",  
                    "inverse-on-surface": "\#f1f1f1",  
                    "surface-variant": "\#e2e2e2",  
                    "on-surface-variant": "\#4c4546",  
                    "surface-bright": "\#f9f9f9",  
                    "on-error-container": "\#93000a",  
                    "tertiary-fixed-dim": "\#c6c6c6",  
                    "surface-main": "\#FFFFFF",  
                    "on-tertiary-fixed-variant": "\#474747",  
                    "surface-tint": "\#5e5e5e",  
                    "on-primary-fixed-variant": "\#474747",  
                    "on-primary-fixed": "\#1b1b1b",  
                    "surface-container-highest": "\#e2e2e2",  
                    "shadow-solid": "\#000000",  
                    "surface-container-lowest": "\#ffffff",  
                    "tertiary-fixed": "\#e2e2e2",  
                    "error": "\#ba1a1a",  
                    "surface-container-high": "\#e8e8e8",  
                    "primary": "\#000000",  
                    "on-primary-container": "\#848484",  
                    "inverse-surface": "\#303030",  
                    "secondary": "\#5d5f5f",  
                    "on-secondary-fixed": "\#1a1c1c",  
                    "surface-container-low": "\#f3f3f3",  
                    "surface-dim": "\#dadada",  
                    "surface": "\#f9f9f9",  
                    "on-secondary-fixed-variant": "\#454747",  
                    "primary-fixed-dim": "\#c6c6c6",  
                    "outline": "\#7e7576",  
                    "on-tertiary-fixed": "\#1b1b1b",  
                    "on-secondary-container": "\#616363",  
                    "on-tertiary-container": "\#848484",  
                    "border-heavy": "\#000000",  
                    "error-container": "\#ffdad6",  
                    "secondary-fixed-dim": "\#c6c6c7",  
                    "on-primary": "\#ffffff",  
                    "primary-fixed": "\#e2e2e2",  
                    "tertiary": "\#000000",  
                    "inverse-primary": "\#c6c6c6",  
                    "surface-container": "\#eeeeee",  
                    "tertiary-container": "\#1b1b1b",  
                    "on-tertiary": "\#ffffff",  
                    "ink-primary": "\#000000"  
            },  
            "borderRadius": {  
                    "DEFAULT": "0px",  
                    "lg": "0px",  
                    "xl": "0px",  
                    "full": "9999px"  
            },  
            "spacing": {  
                    "shadow-lg": "8px",  
                    "margin-page": "32px",  
                    "unit": "4px",  
                    "border-thick": "4px",  
                    "shadow-sm": "2px",  
                    "shadow-md": "4px",  
                    "gutter": "24px",  
                    "border-thin": "2px"  
            },  
            "fontFamily": {  
                    "label-sm": \["Plus Jakarta Sans"\],  
                    "headline-lg": \["Space Grotesk"\],  
                    "display-hero": \["Space Grotesk"\],  
                    "headline-md": \["Space Grotesk"\],  
                    "body-lg": \["Plus Jakarta Sans"\],  
                    "headline-lg-mobile": \["Space Grotesk"\],  
                    "body-md": \["Plus Jakarta Sans"\]  
            },  
            "fontSize": {  
                    "label-sm": \["12px", {"lineHeight": "1.0", "letterSpacing": "0.15em", "fontWeight": "900"}\],  
                    "headline-lg": \["72px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                    "display-hero": \["120px", {"lineHeight": "0.8", "letterSpacing": "-0.05em", "fontWeight": "900"}\],  
                    "headline-md": \["32px", {"lineHeight": "1.1", "letterSpacing": "-0.01em", "fontWeight": "900"}\],  
                    "body-lg": \["18px", {"lineHeight": "1.5", "fontWeight": "700"}\],  
                    "headline-lg-mobile": \["48px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                    "body-md": \["16px", {"lineHeight": "1.5", "fontWeight": "700"}\]  
            }  
          },  
        },  
      }  
    \</script\>  
\<style\>  
        .grid-bg {  
            background-image:   
                linear-gradient(to right, \#00000011 1px, transparent 1px),  
                linear-gradient(to bottom, \#00000011 1px, transparent 1px);  
            background-size: 20px 20px;  
        }  
          
        .press-in:active {  
            transform: translate(4px, 4px);  
            box-shadow: none \!important;  
        }

        .neo-shadow-lg {  
            box-shadow: 8px 8px 0px 0px \#000000;  
        }

        .neo-shadow-md {  
            box-shadow: 4px 4px 0px 0px \#000000;  
        }

        .neo-shadow-sm {  
            box-shadow: 2px 2px 0px 0px \#000000;  
        }

        /\* Material Symbols utility \*/  
        .material-symbols-outlined {  
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;  
        }  
    \</style\>  
\</head\>  
\<body class="bg-background text-ink-primary font-body-md overflow-auto"\>  
\<div class="flex h-screen w-full"\>  
\<\!-- SideNavBar \--\>  
\<aside class="flex flex-col h-full p-gutter gap-4 bg-surface dark:bg-surface-main h-screen w-64 border-r-border-thick border-border-heavy border-r-4 border-black shadow-solid shadow-lg z-50"\>  
\<div class="flex flex-col gap-1 mb-8"\>  
\<a class="hover:opacity-80 transition-opacity" href="{{DATA:SCREEN:SCREEN\_24}}"\>\<h1 class="font-headline-md text-headline-md font-black text-ink-primary dark:text-ink-inverse"\>ResearchRadar\</h1\>\</a\>  
\<p class="font-label-sm text-label-sm text-secondary uppercase"\>AI/ML Tracker\</p\>  
\</div\>  
\<nav class="flex-1 flex flex-col gap-3"\>  
\<\!-- Dashboard \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all group press-in" href="{{DATA:SCREEN:SCREEN\_55}}"\>  
\<span class="material-symbols-outlined" data-icon="dashboard"\>dashboard\</span\>  
\<span class="uppercase tracking-widest font-bold"\>Dashboard\</span\>  
\</a\>  
\<\!-- Papers \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all group press-in" href="{{DATA:SCREEN:SCREEN\_47}}"\>  
\<span class="material-symbols-outlined" data-icon="description"\>description\</span\>  
\<span class="uppercase tracking-widest font-bold"\>Papers\</span\>  
\</a\>  
\<\!-- Search (Active) \--\>  
\<a class="flex items-center gap-3 p-3 bg-primary text-on-primary border-border-thin border-black translate-x-shadow-sm translate-y-shadow-sm shadow-none" href="{{DATA:SCREEN:SCREEN\_39}}"\>  
\<span class="material-symbols-outlined" data-icon="search" style="font-variation-settings: 'FILL' 1;"\>search\</span\>  
\<span class="uppercase tracking-widest font-bold"\>Search\</span\>  
\</a\>  
\<\!-- Ask a Paper \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all group press-in" href="{{DATA:SCREEN:SCREEN\_48}}"\>  
\<span class="material-symbols-outlined" data-icon="chat\_bubble"\>chat\_bubble\</span\>  
\<span class="uppercase tracking-widest font-bold"\>Ask a Paper\</span\>  
\</a\>  
\<\!-- Pipeline \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all group press-in" href="{{DATA:SCREEN:SCREEN\_59}}"\>  
\<span class="material-symbols-outlined" data-icon="account\_tree"\>account\_tree\</span\>  
\<span class="uppercase tracking-widest font-bold"\>Pipeline\</span\>  
\</a\>  
\<\!-- Queries \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all group press-in" href="{{DATA:SCREEN:SCREEN\_45}}"\>  
\<span class="material-symbols-outlined" data-icon="query\_stats"\>query\_stats\</span\>  
\<span class="uppercase tracking-widest font-bold"\>Queries\</span\>  
\</a\>  
\</nav\>  
\<div class="mt-auto pt-8 border-t-2 border-black flex flex-col gap-4"\>  
\<a class="block" href="{{DATA:SCREEN:SCREEN\_15}}"\>\<button class="w-full bg-black text-white p-4 border-4 border-black neo-shadow-md press-in flex items-center justify-center gap-2 uppercase tracking-tighter font-black italic"\>New Analysis\</button\>\</a\>  
\<div class="flex items-center gap-3"\>  
\<div class="w-10 h-10 border-2 border-black neo-shadow-sm overflow-hidden"\>  
\<img class="w-full h-full object-cover" data-alt="A gritty, black and white close-up portrait of a professional researcher wearing classic glasses in a minimalist, high-contrast lighting studio. The style is sharp and neo-brutalist with deep shadows and pure white highlights, reflecting an authoritative and modern aesthetic." src="https://lh3.googleusercontent.com/aida-public/AB6AXuDQfbFyCi79LtPFbNEtqEZ4uUurPoKzGbeXOnqHIJwoeR9XwankVPrjssJQSNjuqo-1fMOi9w-ePhI2RniZ-xrJT0H54Ktnu7SxDj08rlQ0l-Wq9aL2u1P-rBbcpEj1fvo16ZNEDPaE1frDbB5v1GnHglK5VYjknfh\_TIKbjXhtSzzOzuXWTaPs8qxeSTKGXyoKHUP4O2WGW8-MBU\_iXYYkzF3YuXCm6-P2FGiiBReSjPMXM3iV3jD0"\>  
\</div\>  
\<div class="flex flex-col"\>  
\<span class="text-xs font-black uppercase"\>Dr. Aris\</span\>  
\<span class="text-\[10px\] text-secondary uppercase font-bold"\>Lead Analyst\</span\>  
\</div\>  
\</div\>  
\</div\>  
\</aside\>  
\<\!-- Main Content Canvas \--\>  
\<main class="flex-1 flex flex-col overflow-hidden relative"\>  
\<\!-- Grid Background Overlay \--\>  
\<div class="absolute inset-0 grid-bg \-z-10"\>\</div\>  
\<\!-- TopAppBar \--\>  
\<header class="flex items-center justify-between px-gutter py-4 w-full sticky top-0 z-40 bg-surface dark:bg-surface-main border-b-border-thick border-border-heavy border-b-4 border-black shadow-solid shadow-md"\>  
\<div class="flex items-center gap-4 flex-1"\>  
\<span class="font-headline-md text-headline-md font-black uppercase tracking-tighter"\>Search Engine\</span\>  
\</div\>  
\<div class="flex items-center gap-6"\>  
\<div class="hidden md:flex gap-4"\>  
\<span class="material-symbols-outlined p-2 border-2 border-black neo-shadow-sm bg-white cursor-pointer press-in" data-icon="notifications"\>notifications\</span\>  
\<span class="material-symbols-outlined p-2 border-2 border-black neo-shadow-sm bg-white cursor-pointer press-in" data-icon="settings"\>settings\</span\>  
\</div\>  
\</div\>  
\</header\>  
\<\!-- Content Area \--\>  
\<div class="flex-1 overflow-y-auto p-gutter space-y-12"\>  
\<\!-- Hero Search Section \--\>  
\<section class="max-w-5xl mx-auto w-full pt-12"\>  
\<h2 class="font-headline-lg text-headline-lg mb-8 uppercase leading-none"\>Find Knowledge.\</h2\>  
\<div class="relative group"\>  
\<input class="w-full p-8 text-2xl font-black uppercase tracking-tight bg-white border-4 border-black neo-shadow-lg focus:outline-none focus:translate-x-1 focus:translate-y-1 focus:shadow-none transition-all placeholder:text-neutral-300" placeholder="SEARCH FOR PAPERS, AUTHORS, OR DOI..." type="text"\>  
\<button class="absolute right-6 top-1/2 \-translate-y-1/2 bg-black text-white p-4 border-2 border-black neo-shadow-sm press-in"\>  
\<span class="material-symbols-outlined text-4xl" data-icon="search"\>search\</span\>  
\</button\>  
\</div\>  
\<\!-- Filters \--\>  
\<div class="flex flex-wrap gap-4 mt-8"\>  
\<button class="px-6 py-2 bg-black text-white border-2 border-black neo-shadow-sm text-label-sm uppercase press-in"\>All\</button\>  
\<button class="px-6 py-2 bg-white text-black border-2 border-black neo-shadow-sm text-label-sm uppercase hover:bg-neutral-100 transition-colors press-in"\>Recent\</button\>  
\<button class="px-6 py-2 bg-white text-black border-2 border-black neo-shadow-sm text-label-sm uppercase hover:bg-neutral-100 transition-colors press-in"\>By Author\</button\>  
\<button class="px-6 py-2 bg-white text-black border-2 border-black neo-shadow-sm text-label-sm uppercase hover:bg-neutral-100 transition-colors press-in"\>Citations\</button\>  
\<button class="px-6 py-2 bg-white text-black border-2 border-black neo-shadow-sm text-label-sm uppercase hover:bg-neutral-100 transition-colors press-in"\>Open Access\</button\>  
\<div class="ml-auto flex items-center gap-2"\>  
\<span class="text-label-sm uppercase text-secondary"\>Display:\</span\>  
\<span class="material-symbols-outlined cursor-pointer hover:text-black transition-colors" data-icon="grid\_view"\>grid\_view\</span\>  
\<span class="material-symbols-outlined cursor-pointer hover:text-black transition-colors" data-icon="list"\>list\</span\>  
\</div\>  
\</div\>  
\</section\>  
\<\!-- Results Bento Grid \--\>  
\<section class="max-w-6xl mx-auto w-full pb-24"\>  
\<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8"\>  
\<\!-- Result Card 1 \--\>  
\<div class="bg-white border-4 border-black neo-shadow-lg flex flex-col p-8 group hover:-translate-y-1 transition-transform"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<span class="bg-black text-white px-3 py-1 text-xs font-black uppercase tracking-widest"\>Physics\</span\>  
\<span class="material-symbols-outlined cursor-pointer" data-icon="bookmark"\>bookmark\</span\>  
\</div\>  
\<h3 class="font-headline-md text-2xl uppercase leading-none mb-4 group-hover:underline cursor-pointer"\>Quantum Supremacy in Superconducting Systems\</h3\>  
\<p class="text-secondary font-body-md text-sm mb-6 flex-1"\>A deep dive into the latest advancements in quantum error correction and the roadmap to scalable quantum computing modules.\</p\>  
\<div class="border-t-2 border-black pt-4 flex justify-between items-center"\>  
\<span class="text-xs font-black uppercase"\>V. Zhang et al.\</span\>  
\<span class="text-xs font-black uppercase bg-surface-container px-2 py-1"\>2024\</span\>  
\</div\>  
\</div\>  
\<\!-- Result Card 2 (Large Highlight) \--\>  
\<div class="bg-white border-4 border-black neo-shadow-lg flex flex-col p-8 md:col-span-2 group hover:-translate-y-1 transition-transform"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<div class="flex gap-2"\>  
\<span class="bg-black text-white px-3 py-1 text-xs font-black uppercase tracking-widest"\>Machine Learning\</span\>  
\<span class="border-2 border-black px-3 py-1 text-xs font-black uppercase tracking-widest"\>Featured\</span\>  
\</div\>  
\<span class="material-symbols-outlined cursor-pointer" data-icon="star" style="font-variation-settings: 'FILL' 1;"\>star\</span\>  
\</div\>  
\<h3 class="font-headline-md text-4xl uppercase leading-none mb-6 group-hover:underline cursor-pointer"\>Attention Mechanism: The Convergence of Transformers and Vision\</h3\>  
\<div class="flex flex-col md:flex-row gap-8 mb-6"\>  
\<div class="w-full md:w-1/3 aspect-video border-2 border-black overflow-hidden bg-neutral-100"\>  
\<img class="w-full h-full object-cover grayscale" data-alt="A stark, high-contrast schematic illustration of a neural network architecture. The style uses heavy black lines, purely monochromatic white and black spaces, and brutalist geometric shapes. It looks like an engineering blueprint from a futuristic laboratory, focusing on structural symmetry and technical precision." src="https://lh3.googleusercontent.com/aida-public/AB6AXuC7a5P-fdwLHd\_CAFjH\_Nq8GeNvZ1X7deYm1HH2lnYFyRbDzNR3sG\_k724R69jyUTX4PaxZo7B62yK7XPXtqcogFviqptJEliXcjCD7yz6-Or8Jxe2hFtxPZ0tdRmEsVTWZKtUhUnwycTITgQgZPB8dGODjpFyeSmwwHknCCBkhRq56hkaod74oJ8Le0hwvxHsc5BtDSRa9Eyib6HWUKaOexFp0mP8CoAIxVXSf-vAaI4-pR5K1Qnxn"\>  
\</div\>  
\<p class="flex-1 text-secondary font-body-md"\>This comprehensive analysis demonstrates how unified attention layers are replacing traditional convolutional neural networks in 95% of state-of-the-art vision models, reducing latency by 40%.\</p\>  
\</div\>  
\<div class="border-t-2 border-black pt-4 flex justify-between items-center"\>  
\<div class="flex items-center gap-4"\>  
\<span class="text-xs font-black uppercase"\>Dr. Elias Thorne\</span\>  
\<span class="text-xs text-secondary uppercase italic"\>Cited by 1.2k\</span\>  
\</div\>  
\<button class="bg-black text-white px-4 py-2 border-2 border-black neo-shadow-sm uppercase text-xs font-black press-in"\>Download PDF\</button\>  
\</div\>  
\</div\>  
\<\!-- Result Card 3 \--\>  
\<div class="bg-white border-4 border-black neo-shadow-lg flex flex-col p-8 group hover:-translate-y-1 transition-transform"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<span class="bg-black text-white px-3 py-1 text-xs font-black uppercase tracking-widest"\>Bio-Tech\</span\>  
\<span class="material-symbols-outlined cursor-pointer" data-icon="bookmark"\>bookmark\</span\>  
\</div\>  
\<h3 class="font-headline-md text-2xl uppercase leading-none mb-4 group-hover:underline cursor-pointer"\>CRISPR-Cas9: Ethical Boundaries\</h3\>  
\<p class="text-secondary font-body-md text-sm mb-6 flex-1"\>Examining the socio-economic impact of gene editing in agriculture and the proposed global framework for genetic sovereignty.\</p\>  
\<div class="border-t-2 border-black pt-4 flex justify-between items-center"\>  
\<span class="text-xs font-black uppercase"\>Global Ethics Board\</span\>  
\<span class="text-xs font-black uppercase bg-surface-container px-2 py-1"\>2023\</span\>  
\</div\>  
\</div\>  
\<\!-- Result Card 4 \--\>  
\<div class="bg-white border-4 border-black neo-shadow-lg flex flex-col p-8 group hover:-translate-y-1 transition-transform"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<span class="bg-black text-white px-3 py-1 text-xs font-black uppercase tracking-widest"\>Robotics\</span\>  
\<span class="material-symbols-outlined cursor-pointer" data-icon="bookmark"\>bookmark\</span\>  
\</div\>  
\<h3 class="font-headline-md text-2xl uppercase leading-none mb-4 group-hover:underline cursor-pointer"\>Legged Locomotion in Rough Terrains\</h3\>  
\<p class="text-secondary font-body-md text-sm mb-6 flex-1"\>Novel reinforcement learning approaches to quadrupedal stability on unpredictable surfaces using proprioceptive feedback.\</p\>  
\<div class="border-t-2 border-black pt-4 flex justify-between items-center"\>  
\<span class="text-xs font-black uppercase"\>Stanford AI Lab\</span\>  
\<span class="text-xs font-black uppercase bg-surface-container px-2 py-1"\>2024\</span\>  
\</div\>  
\</div\>  
\<\!-- Result Card 5 \--\>  
\<div class="bg-white border-4 border-black neo-shadow-lg flex flex-col p-8 group hover:-translate-y-1 transition-transform"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<span class="bg-black text-white px-3 py-1 text-xs font-black uppercase tracking-widest"\>Linguistics\</span\>  
\<span class="material-symbols-outlined cursor-pointer" data-icon="bookmark"\>bookmark\</span\>  
\</div\>  
\<h3 class="font-headline-md text-2xl uppercase leading-none mb-4 group-hover:underline cursor-pointer"\>Entropy in Natural Language\</h3\>  
\<p class="text-secondary font-body-md text-sm mb-6 flex-1"\>Statistical modeling of language decay and the evolution of digital-native slang in global communication networks.\</p\>  
\<div class="border-t-2 border-black pt-4 flex justify-between items-center"\>  
\<span class="text-xs font-black uppercase"\>Oxford Press\</span\>  
\<span class="text-xs font-black uppercase bg-surface-container px-2 py-1"\>2022\</span\>  
\</div\>  
\</div\>  
\</div\>  
\<\!-- Pagination \--\>  
\<div class="mt-16 flex justify-center items-center gap-4"\>  
\<button class="w-12 h-12 border-4 border-black bg-white flex items-center justify-center neo-shadow-sm press-in"\>  
\<span class="material-symbols-outlined" data-icon="chevron\_left"\>chevron\_left\</span\>  
\</button\>  
\<div class="flex gap-2"\>  
\<span class="w-12 h-12 border-4 border-black bg-black text-white flex items-center justify-center font-black"\>1\</span\>  
\<span class="w-12 h-12 border-4 border-black bg-white flex items-center justify-center font-black cursor-pointer hover:bg-neutral-100 transition-colors"\>2\</span\>  
\<span class="w-12 h-12 border-4 border-black bg-white flex items-center justify-center font-black cursor-pointer hover:bg-neutral-100 transition-colors"\>3\</span\>  
\<span class="w-12 h-12 flex items-center justify-center font-black"\>...\</span\>  
\<span class="w-12 h-12 border-4 border-black bg-white flex items-center justify-center font-black cursor-pointer hover:bg-neutral-100 transition-colors"\>12\</span\>  
\</div\>  
\<button class="w-12 h-12 border-4 border-black bg-white flex items-center justify-center neo-shadow-sm press-in"\>  
\<span class="material-symbols-outlined" data-icon="chevron\_right"\>chevron\_right\</span\>  
\</button\>  
\</div\>  
\</section\>  
\</div\>  
\<\!-- Floating CTA \--\>  
\<a class="fixed bottom-12 right-12 z-50" href="{{DATA:SCREEN:SCREEN\_41}}"\>\<button class="bg-black text-white w-20 h-20 border-4 border-black neo-shadow-lg flex items-center justify-center press-in"\>\<span class="material-symbols-outlined text-4xl" data-icon="add"\>add\</span\>\</button\>\</a\>  
\</main\>  
\</div\>  
\<script\>  
        // Simple micro-interaction for active state highlighting  
        document.querySelectorAll('nav a').forEach(link \=\> {  
            link.addEventListener('click', function(e) {  
                // If this wasn't a real navigation, we'd toggle classes here  
                // For this demo, let's just add a small visual "pop"  
            });  
        });

        // Search bar focus effect  
        const searchInput \= document.querySelector('input\[type="text"\]');  
        searchInput.addEventListener('focus', () \=\> {  
            searchInput.parentElement.classList.add('translate-x-1', 'translate-y-1');  
        });  
        searchInput.addEventListener('blur', () \=\> {  
            searchInput.parentElement.classList.remove('translate-x-1', 'translate-y-1');  
        });  
    \</script\>

\</body\>\</html\>

\<\!-- Queries | Retro Style \[Interactive\] \- Verified \--\>  
\<\!DOCTYPE html\>\<html class="light" lang="en"\>\<head\>  
\<meta charset="utf-8"\>  
\<meta content="width=device-width, initial-scale=1.0" name="viewport"\>  
\<title\>ResearchRadar | Saved Queries\</title\>  
\<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"\>\</script\>  
\<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700;800;900\&amp;family=Plus+Jakarta+Sans:wght@400;500;600;700;800\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<script id="tailwind-config"\>  
        tailwind.config \= {  
            darkMode: "class",  
            theme: {  
                extend: {  
                    "colors": {  
                        "outline-variant": "\#cfc4c5",  
                        "primary-fixed": "\#e2e2e2",  
                        "on-tertiary-fixed-variant": "\#474747",  
                        "on-error-container": "\#93000a",  
                        "primary": "\#000000",  
                        "inverse-primary": "\#c6c6c6",  
                        "surface-dim": "\#dadada",  
                        "error-container": "\#ffdad6",  
                        "surface-main": "\#FFFFFF",  
                        "secondary": "\#5d5f5f",  
                        "tertiary-fixed": "\#e2e2e2",  
                        "surface-container-low": "\#f3f3f3",  
                        "on-surface": "\#1b1b1b",  
                        "surface-container-highest": "\#e2e2e2",  
                        "on-secondary-container": "\#616363",  
                        "tertiary-fixed-dim": "\#c6c6c6",  
                        "on-primary-fixed-variant": "\#474747",  
                        "error": "\#ba1a1a",  
                        "surface-bright": "\#f9f9f9",  
                        "on-primary": "\#ffffff",  
                        "on-secondary-fixed-variant": "\#454747",  
                        "tertiary-container": "\#1b1b1b",  
                        "inverse-surface": "\#303030",  
                        "outline": "\#7e7576",  
                        "secondary-container": "\#dfe0e0",  
                        "primary-fixed-dim": "\#c6c6c7",  
                        "on-primary-fixed": "\#1b1b1b",  
                        "background": "\#f9f9f9",  
                        "surface-container-lowest": "\#ffffff",  
                        "on-error": "\#ffffff",  
                        "primary-container": "\#1b1b1b",  
                        "surface-container-high": "\#e8e8e8",  
                        "surface-container": "\#eeeeee",  
                        "secondary-fixed-dim": "\#c6c6c7",  
                        "on-tertiary-container": "\#848484",  
                        "secondary-fixed": "\#e2e2e2",  
                        "surface-tint": "\#5e5e5e",  
                        "on-secondary": "\#ffffff",  
                        "surface": "\#f9f9f9",  
                        "tertiary": "\#000000",  
                        "surface-variant": "\#e2e2e2",  
                        "on-tertiary-fixed": "\#1b1b1b",  
                        "on-surface-variant": "\#4c4546",  
                        "shadow-solid": "\#000000",  
                        "ink-inverse": "\#FFFFFF",  
                        "on-primary-container": "\#848484",  
                        "inverse-on-surface": "\#f1f1f1",  
                        "on-secondary-fixed": "\#1a1c1c",  
                        "on-background": "\#1b1b1b",  
                        "ink-primary": "\#000000",  
                        "border-heavy": "\#000000",  
                        "on-tertiary": "\#ffffff"  
                    },  
                    "borderRadius": {  
                        "DEFAULT": "0px",  
                        "lg": "0px",  
                        "xl": "0px",  
                        "full": "9999px"  
                    },  
                    "spacing": {  
                        "margin-page": "32px",  
                        "shadow-md": "4px",  
                        "border-thin": "2px",  
                        "unit": "4px",  
                        "shadow-sm": "2px",  
                        "shadow-lg": "8px",  
                        "gutter": "24px",  
                        "border-thick": "4px"  
                    },  
                    "fontFamily": {  
                        "headline-lg": \["Space Grotesk"\],  
                        "headline-md": \["Space Grotesk"\],  
                        "body-md": \["Plus Jakarta Sans"\],  
                        "body-lg": \["Plus Jakarta Sans"\],  
                        "label-sm": \["Plus Jakarta Sans"\]  
                    },  
                    "fontSize": {  
                        "headline-md": \["32px", {"lineHeight": "1.1", "letterSpacing": "-0.01em", "fontWeight": "900"}\],  
                        "headline-lg": \["72px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                        "body-md": \["16px", {"lineHeight": "1.5", "fontWeight": "700"}\],  
                        "body-lg": \["18px", {"lineHeight": "1.5", "fontWeight": "700"}\],  
                        "label-sm": \["12px", {"lineHeight": "1.0", "letterSpacing": "0.1em", "fontWeight": "900"}\]  
                    }  
                }  
            }  
        }  
    \</script\>  
\<style\>  
        .material-symbols-outlined {  
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;  
            vertical-align: middle;  
        }  
        .neo-shadow {  
            box-shadow: 8px 8px 0px 0px \#000000;  
        }  
        .neo-shadow-sm {  
            box-shadow: 4px 4px 0px 0px \#000000;  
        }  
        .btn-press:active {  
            transform: translate(4px, 4px);  
            box-shadow: none \!important;  
        }  
        ::selection {  
            background-color: \#000000;  
            color: \#ffffff;  
        }  
    \</style\>  
\<style\>  
  /\* Custom Neo-Brutalist Scrollbar \*/  
  ::-webkit-scrollbar {  
    width: 16px;  
    height: 16px;  
  }  
  ::-webkit-scrollbar-track {  
    background: \#ffffff;  
    border: 4px solid \#000000;  
  }  
  ::-webkit-scrollbar-thumb {  
    background: \#000000;  
    border: 0px;  
  }  
  ::-webkit-scrollbar-thumb:hover {  
    background: \#333333;  
  }  
  /\* Firefox support \*/  
  \* {  
    scrollbar-width: auto;  
    scrollbar-color: \#000000 \#ffffff;  
  }  
\</style\>\</head\>  
\<body class="bg-background text-on-background font-body-md scrollbar-thin scrollbar-thumb-black scrollbar-track-white border-black"\>  
\<div class="flex min-h-screen"\>  
\<\!-- SideNavBar \- Predicted Component \--\>  
\<aside class="hidden md:flex flex-col h-screen w-64 border-r-border-thick border-border-heavy bg-surface sticky top-0 z-40 shadow-solid shadow-lg"\>  
\<div class="flex flex-col h-full p-gutter gap-6"\>  
\<a class="flex flex-col gap-1 hover:opacity-80 transition-opacity" href="{{DATA:SCREEN:SCREEN\_24}}"\>\<h1 class="font-headline-md text-headline-md font-black text-ink-primary"\>ResearchRadar\</h1\>\<p class="text-secondary text-sm font-bold tracking-tight"\>AI/ML Tracker\</p\>\</a\>  
\<nav class="flex flex-col gap-2 flex-grow"\>  
\<\!-- Dashboard \--\>  
\<a class="flex items-center gap-3 p-3 font-body-md text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_55}}"\>  
\<span class="material-symbols-outlined"\>dashboard\</span\>  
\<span class=""\>Dashboard\</span\>  
\</a\>  
\<\!-- Papers \--\>  
\<a class="flex items-center gap-3 p-3 font-body-md text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_47}}"\>  
\<span class="material-symbols-outlined"\>description\</span\>  
\<span class=""\>Papers\</span\>  
\</a\>  
\<\!-- Search \--\>  
\<a class="flex items-center gap-3 p-3 font-body-md text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_39}}"\>  
\<span class="material-symbols-outlined"\>search\</span\>  
\<span class=""\>Search\</span\>  
\</a\>  
\<\!-- Ask a Paper \--\>  
\<a class="flex items-center gap-3 p-3 font-body-md text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_48}}"\>  
\<span class="material-symbols-outlined"\>chat\_bubble\</span\>  
\<span class=""\>Ask a Paper\</span\>  
\</a\>  
\<\!-- Pipeline \--\>  
\<a class="flex items-center gap-3 p-3 font-body-md text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_59}}"\>  
\<span class="material-symbols-outlined"\>account\_tree\</span\>  
\<span class=""\>Pipeline\</span\>  
\</a\>  
\<\!-- Queries (ACTIVE) \--\>  
\<a class="flex items-center gap-3 p-3 font-body-md bg-primary text-on-primary border-border-thin border-black shadow-none" href="{{DATA:SCREEN:SCREEN\_45}}"\>  
\<span class="material-symbols-outlined"\>query\_stats\</span\>  
\<span class=""\>Queries\</span\>  
\</a\>  
\</nav\>  
\<div class="mt-auto border-t-2 border-black pt-6 flex flex-col gap-4"\>  
\<a class="block w-full" href="{{DATA:SCREEN:SCREEN\_15}}"\>  
\<button class="w-full p-4 bg-primary text-on-primary border-4 border-black shadow-solid-md font-black uppercase text-sm btn-press"\>New Analysis\</button\>  
\</a\>  
\<div class="flex items-center gap-3"\>  
\<div class="w-10 h-10 border-2 border-black bg-surface-container-highest flex items-center justify-center neo-shadow-sm overflow-hidden"\>  
\<img class="w-full h-full object-cover" data-alt="A gritty, black and white high-contrast close-up portrait of a tech-focused researcher wearing chunky glasses. The lighting is harsh, reminiscent of retro computer lab photography, with deep blacks and bright whites. Minimalist and professional." src="https://lh3.googleusercontent.com/aida-public/AB6AXuAg4v-ZeO\_uwUlzG\_q8NIUovgAYREHDL61YeHbqfTSldSxNw1z6zrmKbc7erWXTOTBYqf0wyopp9jbi4sGwyOuUvAgAbd147Rw782v8yE2YOSCkeaXOQwViDFsr4uHQLMjDwWP7pkuwR\_bhY\_PVmw4HEV83IXPWQNlreSNPC8Vs-gULR1AG5to3GIAeBwl\_hkArfZEsE91jHherEw1j50spt5Okdri4njnfsJ-JPrX\_qPB5pJp-JA02"\>  
\</div\>  
\<div\>  
\<p class="text-sm font-black uppercase tracking-tighter"\>Researcher\_01\</p\>  
\<p class="text-xs text-secondary"\>Pro Account\</p\>  
\</div\>  
\</div\>  
\</div\>  
\</div\>  
\</aside\>  
\<\!-- Main Content Canvas \--\>  
\<main class="flex-grow flex flex-col min-h-screen"\>  
\<\!-- TopAppBar \--\>  
\<header class="w-full border-b-border-thick border-border-heavy bg-surface flex items-center justify-between px-gutter py-4 sticky top-0 z-50 shadow-solid shadow-md"\>  
\<div class="flex items-center gap-4"\>  
\<span class="md:hidden material-symbols-outlined text-3xl"\>menu\</span\>  
\<h2 class="font-headline-md text-2xl font-black md:hidden"\>ResearchRadar\</h2\>  
\</div\>  
\<div class="flex items-center gap-4"\>  
\<div class="hidden sm:flex items-center gap-2 border-2 border-black bg-white px-3 py-1 neo-shadow-sm"\>  
\<span class="material-symbols-outlined text-sm"\>search\</span\>  
\<input class="bg-transparent border-none focus:ring-0 text-sm font-bold uppercase tracking-widest placeholder:text-secondary-fixed-dim" placeholder="Global search..." type="text"\>  
\</div\>  
\<button class="w-10 h-10 border-2 border-black flex items-center justify-center btn-press neo-shadow-sm"\>  
\<span class="material-symbols-outlined"\>notifications\</span\>  
\</button\>  
\<button class="w-10 h-10 border-2 border-black flex items-center justify-center btn-press neo-shadow-sm"\>  
\<span class="material-symbols-outlined"\>settings\</span\>  
\</button\>  
\</div\>  
\</header\>  
\<\!-- Page Content \--\>  
\<div class="p-8 md:p-12 max-w-7xl mx-auto w-full space-y-12"\>  
\<\!-- Section Header \--\>  
\<div class="space-y-2 border-b-4 border-black pb-8"\>  
\<h1 class="font-headline-lg text-6xl md:text-headline-lg tracking-tighter uppercase"\>Saved Queries\</h1\>  
\<p class="text-body-lg text-secondary uppercase font-black tracking-widest"\>Advanced Monitoring \&amp; Neural Pipelines\</p\>  
\</div\>  
\<\!-- Add New Query Area \--\>  
\<section class="grid grid-cols-1 lg:grid-cols-12 gap-gutter items-start"\>  
\<div class="lg:col-span-8 bg-white border-4 border-black p-8 neo-shadow"\>  
\<div class="flex items-center gap-3 mb-6"\>  
\<span class="material-symbols-outlined text-3xl"\>add\_circle\</span\>  
\<h3 class="text-2xl font-black uppercase tracking-tight"\>Configure New Query\</h3\>  
\</div\>  
\<div class="space-y-6"\>  
\<div\>  
\<label class="block text-sm font-black uppercase mb-2 tracking-widest"\>Query Parameters\</label\>  
\<input class="w-full border-4 border-black p-4 text-lg font-bold focus:shadow-md transition-all outline-none focus:ring-0 bg-surface-bright" placeholder="e.g. 'Multimodal Learning in Medical Imaging'" type="text"\>  
\</div\>  
\<div class="grid grid-cols-1 md:grid-cols-2 gap-4"\>  
\<div class="border-2 border-black p-4 bg-surface-container-low flex items-center justify-between"\>  
\<span class="font-black text-xs uppercase tracking-widest"\>Source Priority\</span\>  
\<span class="material-symbols-outlined"\>expand\_more\</span\>  
\</div\>  
\<div class="border-2 border-black p-4 bg-surface-container-low flex items-center justify-between"\>  
\<span class="font-black text-xs uppercase tracking-widest"\>Update Frequency\</span\>  
\<span class="material-symbols-outlined"\>expand\_more\</span\>  
\</div\>  
\</div\>  
\<button class="w-full bg-black text-white p-5 text-xl font-black uppercase tracking-widest neo-shadow-sm btn-press transition-all flex items-center justify-center gap-4"\>  
\<span class="material-symbols-outlined"\>rocket\_launch\</span\>  
                                Initialize Query Engine  
                            \</button\>  
\</div\>  
\</div\>  
\<div class="lg:col-span-4 space-y-6"\>  
\<div class="border-4 border-black bg-surface-variant p-6 neo-shadow"\>  
\<h4 class="font-black uppercase text-sm mb-4 tracking-widest underline decoration-2"\>Query Statistics\</h4\>  
\<div class="space-y-4"\>  
\<div class="flex justify-between items-center border-b-2 border-black pb-2"\>  
\<span class="text-sm font-bold"\>Total Tracks\</span\>  
\<span class="font-black"\>12 Active\</span\>  
\</div\>  
\<div class="flex justify-between items-center border-b-2 border-black pb-2"\>  
\<span class="text-sm font-bold"\>Daily Hits\</span\>  
\<span class="font-black"\>1.2k+\</span\>  
\</div\>  
\<div class="flex justify-between items-center"\>  
\<span class="text-sm font-bold"\>Latency\</span\>  
\<span class="font-black"\>240ms\</span\>  
\</div\>  
\</div\>  
\</div\>  
\</div\>  
\</section\>  
\<\!-- Queries Bento Grid \--\>  
\<section class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-8"\>  
\<\!-- Query Card 1 \--\>  
\<div class="bg-white border-4 border-black p-8 neo-shadow hover:translate-x-1 hover:translate-y-1 transition-transform group"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<div class="bg-black text-white px-3 py-1 text-xs font-black uppercase tracking-widest"\>  
                                42 papers found  
                            \</div\>  
\<span class="material-symbols-outlined text-secondary group-hover:text-black cursor-pointer"\>more\_vert\</span\>  
\</div\>  
\<h4 class="text-2xl font-black uppercase leading-tight mb-4 tracking-tighter"\>Large Language Models\</h4\>  
\<p class="text-sm text-secondary font-bold mb-8 uppercase leading-relaxed"\>  
                            Focusing on context window expansion, MoE architectures, and sparse attention mechanisms.  
                        \</p\>  
\<div class="flex gap-2"\>  
\<div class="border-2 border-black px-2 py-1 text-\[10px\] font-black uppercase"\>v.3.2\</div\>  
\<div class="border-2 border-black px-2 py-1 text-\[10px\] font-black uppercase"\>Daily Sync\</div\>  
\</div\>  
\<div class="mt-8 pt-6 border-t-2 border-black flex justify-between items-center"\>  
\<span class="text-xs font-black uppercase tracking-widest text-secondary"\>Last: 2h ago\</span\>  
\<button class="bg-white border-2 border-black p-2 neo-shadow-sm btn-press flex items-center"\>  
\<span class="material-symbols-outlined"\>arrow\_forward\</span\>  
\</button\>  
\</div\>  
\</div\>  
\<\!-- Query Card 2 \--\>  
\<div class="bg-white border-4 border-black p-8 neo-shadow hover:translate-x-1 hover:translate-y-1 transition-transform group"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<div class="bg-black text-white px-3 py-1 text-xs font-black uppercase tracking-widest"\>  
                                18 papers found  
                            \</div\>  
\<span class="material-symbols-outlined text-secondary group-hover:text-black cursor-pointer"\>more\_vert\</span\>  
\</div\>  
\<h4 class="text-2xl font-black uppercase leading-tight mb-4 tracking-tighter"\>Reinforcement Learning\</h4\>  
\<p class="text-sm text-secondary font-bold mb-8 uppercase leading-relaxed"\>  
                            Preference optimization techniques (DPO, RLHF) and multi-agent world models.  
                        \</p\>  
\<div class="flex gap-2"\>  
\<div class="border-2 border-black px-2 py-1 text-\[10px\] font-black uppercase"\>v.1.0\</div\>  
\<div class="border-2 border-black px-2 py-1 text-\[10px\] font-black uppercase"\>Realtime\</div\>  
\</div\>  
\<div class="mt-8 pt-6 border-t-2 border-black flex justify-between items-center"\>  
\<span class="text-xs font-black uppercase tracking-widest text-secondary"\>Last: 15m ago\</span\>  
\<button class="bg-white border-2 border-black p-2 neo-shadow-sm btn-press flex items-center"\>  
\<span class="material-symbols-outlined"\>arrow\_forward\</span\>  
\</button\>  
\</div\>  
\</div\>  
\<\!-- Query Card 3 (Empty State / Add CTA) \--\>  
\<a class="bg-surface-container-high border-4 border-black border-dashed p-8 flex flex-col items-center justify-center text-center space-y-4 hover:bg-white transition-colors cursor-pointer neo-shadow" href="{{DATA:SCREEN:SCREEN\_41}}"\>\<span class="material-symbols-outlined text-5xl"\>manage\_search\</span\>\<div\>\<h4 class="text-xl font-black uppercase tracking-tighter"\>New Pipeline\</h4\>\<p class="text-xs text-secondary font-bold uppercase"\>Define a custom tracking agent\</p\>\</div\>\</a\>  
\<\!-- Query Card 4 \--\>  
\<div class="bg-white border-4 border-black p-8 neo-shadow hover:translate-x-1 hover:translate-y-1 transition-transform group"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<div class="bg-black text-white px-3 py-1 text-xs font-black uppercase tracking-widest"\>  
                                09 papers found  
                            \</div\>  
\<span class="material-symbols-outlined text-secondary group-hover:text-black cursor-pointer"\>more\_vert\</span\>  
\</div\>  
\<h4 class="text-2xl font-black uppercase leading-tight mb-4 tracking-tighter"\>Visual Transformers\</h4\>  
\<p class="text-sm text-secondary font-bold mb-8 uppercase leading-relaxed"\>  
                            Global attention in high-res imaging and hierarchical ViT backbones for robotics.  
                        \</p\>  
\<div class="flex gap-2"\>  
\<div class="border-2 border-black px-2 py-1 text-\[10px\] font-black uppercase"\>v.0.8\</div\>  
\<div class="border-2 border-black px-2 py-1 text-\[10px\] font-black uppercase"\>Weekly\</div\>  
\</div\>  
\<div class="mt-8 pt-6 border-t-2 border-black flex justify-between items-center"\>  
\<span class="text-xs font-black uppercase tracking-widest text-secondary"\>Last: 3d ago\</span\>  
\<button class="bg-white border-2 border-black p-2 neo-shadow-sm btn-press flex items-center"\>  
\<span class="material-symbols-outlined"\>arrow\_forward\</span\>  
\</button\>  
\</div\>  
\</div\>  
\<\!-- Query Card 5 \--\>  
\<div class="bg-white border-4 border-black p-8 neo-shadow hover:translate-x-1 hover:translate-y-1 transition-transform group"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<div class="bg-black text-white px-3 py-1 text-xs font-black uppercase tracking-widest"\>  
                                124 papers found  
                            \</div\>  
\<span class="material-symbols-outlined text-secondary group-hover:text-black cursor-pointer"\>more\_vert\</span\>  
\</div\>  
\<h4 class="text-2xl font-black uppercase leading-tight mb-4 tracking-tighter"\>Prompt Engineering\</h4\>  
\<p class="text-sm text-secondary font-bold mb-8 uppercase leading-relaxed"\>  
                            Automated red-teaming and Chain-of-Thought reasoning path optimization patterns.  
                        \</p\>  
\<div class="flex gap-2"\>  
\<div class="border-2 border-black px-2 py-1 text-\[10px\] font-black uppercase"\>v.4.1\</div\>  
\<div class="border-2 border-black px-2 py-1 text-\[10px\] font-black uppercase"\>Daily Sync\</div\>  
\</div\>  
\<div class="mt-8 pt-6 border-t-2 border-black flex justify-between items-center"\>  
\<span class="text-xs font-black uppercase tracking-widest text-secondary"\>Last: 8h ago\</span\>  
\<button class="bg-white border-2 border-black p-2 neo-shadow-sm btn-press flex items-center"\>  
\<span class="material-symbols-outlined"\>arrow\_forward\</span\>  
\</button\>  
\</div\>  
\</div\>  
\</section\>  
\<\!-- System Log / Bottom Panel \--\>  
\<section class="bg-black text-white border-4 border-black p-6 neo-shadow"\>  
\<div class="flex items-center gap-3 mb-4"\>  
\<span class="material-symbols-outlined text-primary-fixed-dim"\>terminal\</span\>  
\<h4 class="font-black uppercase tracking-widest text-sm"\>System Update Stream\</h4\>  
\</div\>  
\<div class="font-mono text-xs space-y-2 opacity-80"\>  
\<p class=""\>\<span class="text-primary-fixed-dim"\>\[OK\]\</span\> Query 'Large Language Models' synced successfully. Found 3 new pre-prints.\</p\>  
\<p class=""\>\<span class="text-primary-fixed-dim"\>\[SYNC\]\</span\> Processing archival data from ArXiv for 'Reinforcement Learning'...\</p\>  
\<p class=""\>\<span class="text-primary-fixed-dim"\>\[INFO\]\</span\> New cluster detected in 'Visual Transformers' (N=5).\</p\>  
\</div\>  
\</section\>  
\</div\>  
\<\!-- Mobile Bottom Nav \- Predictive Rule \--\>  
\<nav class="md:hidden sticky bottom-0 w-full bg-surface border-t-border-thick border-border-heavy flex items-center justify-around py-4 z-50"\>  
\<a class="flex flex-col items-center gap-1 text-secondary" href="{{DATA:SCREEN:SCREEN\_10}}"\>  
\<span class="material-symbols-outlined"\>dashboard\</span\>  
\</a\>  
\<a class="flex flex-col items-center gap-1 text-secondary" href="{{DATA:SCREEN:SCREEN\_46}}"\>  
\<span class="material-symbols-outlined"\>description\</span\>  
\</a\>  
\<a class="flex flex-col items-center gap-1 text-ink-primary border-b-4 border-black pb-1" href="{{DATA:SCREEN:SCREEN\_39}}"\>  
\<span class="material-symbols-outlined"\>query\_stats\</span\>  
\</a\>  
\<a class="flex flex-col items-center gap-1 text-secondary" href="{{DATA:SCREEN:SCREEN\_38}}"\>  
\<span class="material-symbols-outlined"\>search\</span\>  
\</a\>  
\<a class="flex flex-col items-center gap-1 text-secondary" href="{{DATA:SCREEN:SCREEN\_42}}"\>  
\<span class="material-symbols-outlined"\>add\_circle\</span\>  
\</a\>  
\</nav\>  
\</main\>  
\</div\>  
\<\!-- Micro-interaction JS \--\>  
\<script\>  
        document.querySelectorAll('.btn-press').forEach(button \=\> {  
            button.addEventListener('mousedown', () \=\> {  
                button.classList.add('translate-x-1', 'translate-y-1');  
            });  
            button.addEventListener('mouseup', () \=\> {  
                button.classList.remove('translate-x-1', 'translate-y-1');  
            });  
            button.addEventListener('mouseleave', () \=\> {  
                button.classList.remove('translate-x-1', 'translate-y-1');  
            });  
        });  
    \</script\>

\</body\>\</html\>

\<\!-- Papers | Retro Style \[Interactive\] \- Verified \--\>  
\<\!DOCTYPE html\>\<html class="light" lang="en"\>\<head\>  
\<meta charset="utf-8"\>  
\<meta content="width=device-width, initial-scale=1.0" name="viewport"\>  
\<title\>ResearchRadar | Papers Library\</title\>  
\<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"\>\</script\>  
\<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..900\&amp;family=Plus+Jakarta+Sans:wght@200..800\&amp;family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@100..900\&amp;family=Space+Grotesk:wght@100..900\&amp;display=swap" rel="stylesheet"\>  
\<script id="tailwind-config"\>  
        tailwind.config \= {  
            darkMode: "class",  
            theme: {  
                extend: {  
                    "colors": {  
                        "on-primary-container": "\#848484",  
                        "primary-fixed": "\#e2e2e2",  
                        "on-primary-fixed": "\#1b1b1b",  
                        "on-error-container": "\#93000a",  
                        "on-secondary": "\#ffffff",  
                        "secondary-fixed": "\#e2e2e2",  
                        "on-secondary-fixed-variant": "\#454747",  
                        "error": "\#ba1a1a",  
                        "error-container": "\#ffdad6",  
                        "surface-container-lowest": "\#ffffff",  
                        "surface-main": "\#FFFFFF",  
                        "surface-tint": "\#5e5e5e",  
                        "on-primary": "\#ffffff",  
                        "primary": "\#000000",  
                        "inverse-surface": "\#303030",  
                        "on-primary-fixed-variant": "\#474747",  
                        "on-secondary-fixed": "\#1a1c1c",  
                        "ink-primary": "\#000000",  
                        "outline-variant": "\#cfc4c5",  
                        "shadow-solid": "\#000000",  
                        "outline": "\#7e7576",  
                        "background": "\#f9f9f9",  
                        "secondary": "\#5d5f5f",  
                        "secondary-container": "\#dfe0e0",  
                        "on-surface": "\#1b1b1b",  
                        "surface-bright": "\#f9f9f9",  
                        "tertiary-fixed-dim": "\#c6c6c6",  
                        "on-background": "\#1b1b1b",  
                        "on-tertiary-fixed-variant": "\#474747",  
                        "on-surface-variant": "\#4c4546",  
                        "on-error": "\#ffffff",  
                        "secondary-fixed-dim": "\#c6c6c7",  
                        "surface": "\#f9f9f9",  
                        "surface-dim": "\#dadada",  
                        "inverse-on-surface": "\#f1f1f1",  
                        "tertiary-fixed": "\#e2e2e2",  
                        "surface-container-highest": "\#e2e2e2",  
                        "on-secondary-container": "\#616363",  
                        "surface-container-high": "\#e8e8e8",  
                        "primary-fixed-dim": "\#c6c6c6",  
                        "surface-container": "\#eeeeee",  
                        "tertiary-container": "\#1b1b1b",  
                        "ink-inverse": "\#FFFFFF",  
                        "on-tertiary-fixed": "\#1b1b1b",  
                        "surface-container-low": "\#f3f3f3",  
                        "primary-container": "\#1b1b1b",  
                        "on-tertiary-container": "\#848484",  
                        "inverse-primary": "\#c6c6c6",  
                        "border-heavy": "\#000000",  
                        "surface-variant": "\#e2e2e2",  
                        "tertiary": "\#000000",  
                        "on-tertiary": "\#ffffff"  
                    },  
                    "borderRadius": {  
                        "DEFAULT": "0px",  
                        "lg": "0px",  
                        "xl": "0px",  
                        "full": "0px"  
                    },  
                    "spacing": {  
                        "unit": "4px",  
                        "shadow-md": "4px",  
                        "border-thin": "2px",  
                        "gutter": "24px",  
                        "border-thick": "4px",  
                        "margin-page": "32px",  
                        "shadow-lg": "8px",  
                        "shadow-sm": "2px"  
                    },  
                    "fontFamily": {  
                        "display-hero": \["Space Grotesk"\],  
                        "headline-lg": \["Space Grotesk"\],  
                        "body-md": \["Plus Jakarta Sans"\],  
                        "label-sm": \["Plus Jakarta Sans"\],  
                        "headline-md": \["Space Grotesk"\],  
                        "body-lg": \["Plus Jakarta Sans"\]  
                    },  
                    "fontSize": {  
                        "display-hero": \["120px", {"lineHeight": "0.8", "letterSpacing": "-0.05em", "fontWeight": "900"}\],  
                        "headline-lg": \["72px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                        "body-md": \["16px", {"lineHeight": "1.5", "fontWeight": "700"}\],  
                        "label-sm": \["12px", {"lineHeight": "1.0", "letterSpacing": "0.1em", "fontWeight": "900"}\],  
                        "headline-md": \["32px", {"lineHeight": "1.1", "letterSpacing": "-0.01em", "fontWeight": "900"}\],  
                        "body-lg": \["18px", {"lineHeight": "1.5", "fontWeight": "700"}\]  
                    }  
                }  
            }  
        }  
    \</script\>  
\<style\>  
        .material-symbols-outlined {  
            font-variation-settings: 'FILL' 0, 'wght' 700, 'GRAD' 0, 'opsz' 24;  
        }  
        .neo-shadow-lg { box-shadow: 8px 8px 0px 0px \#000000; }  
        .neo-shadow-md { box-shadow: 4px 4px 0px 0px \#000000; }  
        .neo-shadow-sm { box-shadow: 2px 2px 0px 0px \#000000; }  
          
        .active-nav-transition {  
            transition: transform 0.1s ease-in-out, box-shadow 0.1s ease-in-out;  
        }  
        .neo-button:active {  
            transform: translate(4px, 4px);  
            box-shadow: none;  
        }  
          
        /\* Hide scrollbar for clean aesthetic \*/  
        ::-webkit-scrollbar { width: 8px; }  
        ::-webkit-scrollbar-track { background: \#f9f9f9; }  
        ::-webkit-scrollbar-thumb { background: \#000000; border: 2px solid \#f9f9f9; }  
    \</style\>  
\</head\>  
\<body class="bg-background text-ink-primary font-body-md overflow-y-auto overflow-x-auto"\>  
\<div class="flex h-screen overflow-hidden"\>  
\<\!-- SideNavBar \- JSON Execution \--\>  
\<aside class="hidden md:flex flex-col h-full p-gutter gap-4 bg-surface border-r-4 border-black w-64 shadow-solid shadow-lg z-50"\>  
\<div class="mb-8"\>  
\<h1 class="font-headline-md text-headline-md font-black text-ink-primary"\>\<a class="" href="{{DATA:SCREEN:SCREEN\_24}}"\>ResearchRadar\</a\>\</h1\>  
\<p class="text-xs font-bold tracking-widest uppercase opacity-60"\>AI/ML Tracker\</p\>  
\</div\>  
\<nav class="flex flex-col gap-2 flex-grow"\>  
\<\!-- Dashboard \--\>  
\<a class="flex items-center gap-3 p-3 transition-all text-ink-primary hover:bg-secondary-container hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_55}}"\>  
\<span class="material-symbols-outlined"\>dashboard\</span\>  
\<span class="font-body-md"\>Dashboard\</span\>  
\</a\>  
\<\!-- Papers (ACTIVE) \--\>  
\<a class="flex items-center gap-3 p-3 bg-primary text-on-primary border-2 border-black active-nav-transition translate-x-shadow-sm translate-y-shadow-sm shadow-none" href="{{DATA:SCREEN:SCREEN\_47}}"\>  
\<span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;"\>description\</span\>  
\<span class="font-body-md"\>Papers\</span\>  
\</a\>  
\<\!-- Search \--\>  
\<a class="flex items-center gap-3 p-3 transition-all text-ink-primary hover:bg-secondary-container hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_39}}"\>  
\<span class="material-symbols-outlined"\>search\</span\>  
\<span class="font-body-md"\>Search\</span\>  
\</a\>  
\<\!-- Ask a Paper \--\>  
\<a class="flex items-center gap-3 p-3 transition-all text-ink-primary hover:bg-secondary-container hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_48}}"\>  
\<span class="material-symbols-outlined"\>chat\_bubble\</span\>  
\<span class="font-body-md"\>Ask a Paper\</span\>  
\</a\>  
\<\!-- Pipeline \--\>  
\<a class="flex items-center gap-3 p-3 transition-all text-ink-primary hover:bg-secondary-container hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_59}}"\>  
\<span class="material-symbols-outlined"\>account\_tree\</span\>  
\<span class="font-body-md"\>Pipeline\</span\>  
\</a\>  
\<\!-- Queries \--\>  
\<a class="flex items-center gap-3 p-3 transition-all text-ink-primary hover:bg-secondary-container hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_45}}"\>  
\<span class="material-symbols-outlined"\>query\_stats\</span\>  
\<span class="font-body-md"\>Queries\</span\>  
\</a\>  
\</nav\>  
\<div class="mt-auto border-t-2 border-black pt-4"\>  
\<a class="w-full bg-primary text-on-primary font-black py-4 border-4 border-black neo-shadow-md neo-button flex items-center justify-center gap-2 transition-all" href="{{DATA:SCREEN:SCREEN\_15}}"\>\<span class="material-symbols-outlined"\>add\</span\>New Analysis\</a\>  
\</div\>  
\</aside\>  
\<\!-- Main Content Area \--\>  
\<main class="flex-grow flex flex-col overflow-y-auto"\>  
\<\!-- TopAppBar \- JSON Execution \--\>  
\<header class="flex items-center justify-between px-gutter py-4 w-full sticky top-0 z-40 bg-surface border-b-4 border-black shadow-solid shadow-md"\>  
\<div class="flex items-center gap-8"\>  
\<div class="md:hidden"\>  
\<a href="{{DATA:SCREEN:SCREEN\_28}}"\>\<h1 class="font-headline-md text-headline-md font-black text-ink-primary"\>RR\</h1\>\</a\>  
\</div\>  
\<\!-- Action Buttons \--\>  
\<div class="flex gap-4"\>  
\<button class="bg-white text-black px-4 py-2 border-2 border-black font-black neo-shadow-sm neo-button flex items-center gap-2"\>  
\<span class="material-symbols-outlined"\>sync\</span\>  
                            Sync arXiv  
                        \</button\>  
\<button class="bg-white text-black px-4 py-2 border-2 border-black font-black neo-shadow-sm neo-button flex items-center gap-2"\>  
\<span class="material-symbols-outlined"\>file\_download\</span\>  
                            Export Library  
                        \</button\>  
\</div\>  
\</div\>  
\<div class="flex items-center gap-6"\>  
\<div class="hidden lg:flex items-center bg-white border-2 border-black px-3 py-1 neo-shadow-sm"\>  
\<span class="material-symbols-outlined text-secondary mr-2"\>search\</span\>  
\<input class="bg-transparent border-none focus:ring-0 font-body-md w-64" placeholder="Search local library..." type="text"\>  
\</div\>  
\<div class="flex items-center gap-4"\>  
\<button class="material-symbols-outlined text-ink-primary hover:scale-110 transition-transform"\>notifications\</button\>  
\<button class="material-symbols-outlined text-ink-primary hover:scale-110 transition-transform"\>settings\</button\>  
\<div class="w-10 h-10 border-2 border-black bg-surface-container-highest flex items-center justify-center font-black"\>  
                            JD  
                        \</div\>  
\</div\>  
\</div\>  
\</header\>  
\<\!-- Library View \--\>  
\<div class="p-margin-page"\>  
\<\!-- Page Header & Filters \--\>  
\<div class="flex flex-col md:flex-row md:items-end justify-between gap-6 mb-12"\>  
\<div\>  
\<h2 class="font-headline-lg text-headline-lg font-black uppercase mb-2"\>Papers\</h2\>  
\<p class="font-body-lg text-secondary"\>Showing 247 academic entries stored in your local cache.\</p\>  
\</div\>  
\<div class="flex flex-wrap gap-2"\>  
\<span class="px-4 py-2 bg-black text-white font-black border-2 border-black neo-shadow-sm"\>CS.LG\</span\>  
\<span class="px-4 py-2 bg-black text-white font-black border-2 border-black neo-shadow-sm"\>CS.AI\</span\>  
\<span class="px-4 py-2 bg-black text-white font-black border-2 border-black neo-shadow-sm"\>CS.CV\</span\>  
\<button class="px-4 py-2 bg-white text-black font-black border-2 border-black neo-shadow-sm flex items-center gap-1 hover:bg-secondary-container transition-colors"\>  
\<span class="material-symbols-outlined text-sm"\>filter\_list\</span\>  
                            All Filters  
                        \</button\>  
\</div\>  
\</div\>  
\<\!-- Bento Grid / Card Layout \--\>  
\<div class="grid grid-cols-1 lg:grid-cols-2 xl:grid-cols-3 gap-gutter"\>  
\<\!-- Paper Card 1 \--\>  
\<div class="bg-white border-4 border-black p-gutter neo-shadow-lg flex flex-col group hover:-translate-y-1 transition-transform"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<span class="bg-surface-container-highest px-3 py-1 border-2 border-black font-black text-label-sm"\>23 OCT 2023\</span\>  
\<button class="material-symbols-outlined opacity-40 hover:opacity-100 transition-opacity"\>bookmark\</button\>  
\</div\>  
\<h3 class="font-headline-md text-\[24px\] font-black leading-tight mb-4 group-hover:underline cursor-pointer"\>  
                            Attention Is All You Need: Transformers in the Age of Generative AI  
                        \</h3\>  
\<p class="text-secondary font-body-md mb-8 flex-grow"\>  
                            Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., ... \&amp; Polosukhin, I.  
                        \</p\>  
\<div class="border-t-2 border-black pt-4 flex justify-between items-center"\>  
\<div class="flex items-center gap-4"\>  
\<div class="flex items-center gap-1 font-black"\>  
\<span class="material-symbols-outlined text-sm"\>format\_quote\</span\>  
\<span class=""\>84.2K\</span\>  
\</div\>  
\<div class="flex items-center gap-1 font-black"\>  
\<span class="material-symbols-outlined text-sm"\>share\</span\>  
\<span class=""\>1.2K\</span\>  
\</div\>  
\</div\>  
\<span class="font-black text-label-sm opacity-60"\>CS.CL, CS.LG\</span\>  
\</div\>  
\</div\>  
\<\!-- Paper Card 2 \--\>  
\<div class="bg-white border-4 border-black p-gutter neo-shadow-lg flex flex-col group hover:-translate-y-1 transition-transform"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<span class="bg-surface-container-highest px-3 py-1 border-2 border-black font-black text-label-sm"\>15 NOV 2023\</span\>  
\<button class="material-symbols-outlined opacity-100 text-black"\>bookmark\</button\>  
\</div\>  
\<h3 class="font-headline-md text-\[24px\] font-black leading-tight mb-4 group-hover:underline cursor-pointer"\>  
                            Deep Residual Learning for Image Recognition  
                        \</h3\>  
\<p class="text-secondary font-body-md mb-8 flex-grow"\>  
                            He, K., Zhang, X., Ren, S., \&amp; Sun, J.  
                        \</p\>  
\<div class="border-t-2 border-black pt-4 flex justify-between items-center"\>  
\<div class="flex items-center gap-4"\>  
\<div class="flex items-center gap-1 font-black"\>  
\<span class="material-symbols-outlined text-sm"\>format\_quote\</span\>  
\<span class=""\>156.7K\</span\>  
\</div\>  
\</div\>  
\<span class="font-black text-label-sm opacity-60"\>CS.CV\</span\>  
\</div\>  
\</div\>  
\<\!-- Paper Card 3 (Feature/Visual Card) \--\>  
\<div class="lg:col-span-1 xl:col-span-1 bg-black text-white border-4 border-black p-gutter neo-shadow-lg flex flex-col justify-between"\>  
\<div\>  
\<div class="flex items-center gap-2 mb-4"\>  
\<span class="material-symbols-outlined text-error"\>trending\_up\</span\>  
\<span class="font-black text-label-sm tracking-widest uppercase"\>Hot Topic\</span\>  
\</div\>  
\<h3 class="font-headline-md text-\[28px\] font-black leading-none mb-6"\>  
                                MULTI-AGENT COLLABORATION IN REASONING TASKS  
                            \</h3\>  
\<div class="h-24 w-full bg-on-primary-container/20 border-2 border-white/20 mb-6 flex items-center justify-center"\>  
\<\!-- Minimal representation of data flow \--\>  
\<div class="flex gap-2"\>  
\<div class="w-1 h-8 bg-white"\>\</div\>  
\<div class="w-1 h-12 bg-white"\>\</div\>  
\<div class="w-1 h-6 bg-white"\>\</div\>  
\<div class="w-1 h-10 bg-white"\>\</div\>  
\<div class="w-1 h-14 bg-white"\>\</div\>  
\</div\>  
\</div\>  
\</div\>  
\<button class="w-full bg-white text-black font-black py-3 border-2 border-white neo-button"\>  
                            Explore Newest Trends  
                        \</button\>  
\</div\>  
\<\!-- Paper Card 4 \--\>  
\<div class="bg-white border-4 border-black p-gutter neo-shadow-lg flex flex-col group hover:-translate-y-1 transition-transform"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<span class="bg-surface-container-highest px-3 py-1 border-2 border-black font-black text-label-sm"\>02 JAN 2024\</span\>  
\<button class="material-symbols-outlined opacity-40 hover:opacity-100 transition-opacity"\>bookmark\</button\>  
\</div\>  
\<h3 class="font-headline-md text-\[24px\] font-black leading-tight mb-4 group-hover:underline cursor-pointer"\>  
                            Direct Preference Optimization: Your Language Model is Secretly a Reward Model  
                        \</h3\>  
\<p class="text-secondary font-body-md mb-8 flex-grow"\>  
                            Rafailov, R., Sharma, A., Mitchell, E., Ermon, S., Manning, C. D., \&amp; Finn, C.  
                        \</p\>  
\<div class="border-t-2 border-black pt-4 flex justify-between items-center"\>  
\<div class="flex items-center gap-4"\>  
\<div class="flex items-center gap-1 font-black"\>  
\<span class="material-symbols-outlined text-sm"\>format\_quote\</span\>  
\<span class=""\>428\</span\>  
\</div\>  
\</div\>  
\<span class="font-black text-label-sm opacity-60"\>CS.LG, AI.RL\</span\>  
\</div\>  
\</div\>  
\<\!-- Paper Card 5 \--\>  
\<div class="bg-white border-4 border-black p-gutter neo-shadow-lg flex flex-col group hover:-translate-y-1 transition-transform"\>  
\<div class="flex justify-between items-start mb-6"\>  
\<span class="bg-surface-container-highest px-3 py-1 border-2 border-black font-black text-label-sm"\>18 DEC 2023\</span\>  
\<button class="material-symbols-outlined opacity-40 hover:opacity-100 transition-opacity"\>bookmark\</button\>  
\</div\>  
\<h3 class="font-headline-md text-\[24px\] font-black leading-tight mb-4 group-hover:underline cursor-pointer"\>  
                            LoRA: Low-Rank Adaptation of Large Language Models  
                        \</h3\>  
\<p class="text-secondary font-body-md mb-8 flex-grow"\>  
                            Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., ... \&amp; Chen, W.  
                        \</p\>  
\<div class="border-t-2 border-black pt-4 flex justify-between items-center"\>  
\<div class="flex items-center gap-4"\>  
\<div class="flex items-center gap-1 font-black"\>  
\<span class="material-symbols-outlined text-sm"\>format\_quote\</span\>  
\<span class=""\>2.1K\</span\>  
\</div\>  
\</div\>  
\<span class="font-black text-label-sm opacity-60"\>CS.LG, CS.CL\</span\>  
\</div\>  
\</div\>  
\<\!-- Paper Card 6 (Empty State / Add Paper) \--\>  
\<a class="border-4 border-dashed border-black p-gutter flex flex-col items-center justify-center group cursor-pointer hover:bg-secondary-container transition-colors" href="{{DATA:SCREEN:SCREEN\_41}}"\>  
\<div class="w-16 h-16 border-4 border-black flex items-center justify-center mb-4 group-hover:rotate-90 transition-transform"\>  
\<span class="material-symbols-outlined text-3xl"\>add\</span\>  
\</div\>  
\<span class="font-black uppercase tracking-widest text-center"\>Add Custom DOI\</span\>  
\</a\>  
\</div\>  
\<\!-- Footer Pagination \--\>  
\<div class="mt-16 flex items-center justify-center gap-4"\>  
\<button class="w-12 h-12 border-4 border-black flex items-center justify-center font-black neo-shadow-sm neo-button bg-white"\>  
\<span class="material-symbols-outlined"\>chevron\_left\</span\>  
\</button\>  
\<div class="flex gap-2"\>  
\<button class="w-12 h-12 border-4 border-black flex items-center justify-center font-black bg-black text-white translate-x-1 translate-y-1 shadow-none"\>1\</button\>  
\<button class="w-12 h-12 border-4 border-black flex items-center justify-center font-black bg-white neo-shadow-sm neo-button"\>2\</button\>  
\<button class="w-12 h-12 border-4 border-black flex items-center justify-center font-black bg-white neo-shadow-sm neo-button"\>3\</button\>  
\<span class="w-12 h-12 flex items-center justify-center font-black"\>...\</span\>  
\<button class="w-12 h-12 border-4 border-black flex items-center justify-center font-black bg-white neo-shadow-sm neo-button"\>12\</button\>  
\</div\>  
\<button class="w-12 h-12 border-4 border-black flex items-center justify-center font-black neo-shadow-sm neo-button bg-white"\>  
\<span class="material-symbols-outlined"\>chevron\_right\</span\>  
\</button\>  
\</div\>  
\</div\>  
\</main\>  
\</div\>  
\<\!-- Floating Action Button \- Contextually appropriate for Library \--\>  
\<a class="fixed bottom-gutter right-gutter w-20 h-20 bg-black text-white border-4 border-black neo-shadow-lg flex items-center justify-center z-50 neo-button active:shadow-none translate-x-0 translate-y-0 active:translate-x-2 active:translate-y-2" href="{{DATA:SCREEN:SCREEN\_41}}"\>\<span class="material-symbols-outlined text-3xl"\>upload\_file\</span\>\</a\>  
\<script\>  
        // Micro-interaction for filter chips  
        document.querySelectorAll('.filter-chip').forEach(chip \=\> {  
            chip.addEventListener('click', () \=\> {  
                chip.classList.toggle('bg-black');  
                chip.classList.toggle('text-white');  
                chip.classList.toggle('bg-white');  
                chip.classList.toggle('text-black');  
            });  
        });

        // Basic search simulation  
        const searchInput \= document.querySelector('input\[type="text"\]');  
        if(searchInput) {  
            searchInput.addEventListener('focus', () \=\> {  
                searchInput.parentElement.classList.add('translate-x-1', 'translate-y-1', 'shadow-none');  
            });  
            searchInput.addEventListener('blur', () \=\> {  
                searchInput.parentElement.classList.remove('translate-x-1', 'translate-y-1', 'shadow-none');  
            });  
        }  
    \</script\>

\</body\>\</html\>

\<\!-- Ask a Paper | Retro Style \[Interactive\] \- Verified \--\>  
\<\!DOCTYPE html\>\<html class="light" lang="en"\>\<head\>  
\<meta charset="utf-8"\>  
\<meta content="width=device-width, initial-scale=1.0" name="viewport"\>  
\<title\>ResearchRadar | Ask a Paper\</title\>  
\<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"\>\</script\>  
\<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700;800;900\&amp;family=Plus+Jakarta+Sans:ital,wght@0,200..800;1,200..800\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<script id="tailwind-config"\>  
        tailwind.config \= {  
            darkMode: "class",  
            theme: {  
                extend: {  
                    "colors": {  
                        "error": "\#ba1a1a",  
                        "surface-container-low": "\#f3f3f3",  
                        "surface-container-high": "\#e8e8e8",  
                        "error-container": "\#ffdad6",  
                        "primary": "\#000000",  
                        "on-secondary-fixed-variant": "\#454747",  
                        "ink-inverse": "\#FFFFFF",  
                        "surface-container-lowest": "\#ffffff",  
                        "shadow-solid": "\#000000",  
                        "background": "\#f9f9f9",  
                        "on-primary-container": "\#848484",  
                        "surface-container": "\#eeeeee",  
                        "outline": "\#7e7576",  
                        "tertiary-fixed": "\#e2e2e2",  
                        "inverse-on-surface": "\#f1f1f1",  
                        "on-tertiary-container": "\#848484",  
                        "on-primary-fixed": "\#1b1b1b",  
                        "inverse-surface": "\#303030",  
                        "ink-primary": "\#000000",  
                        "surface-main": "\#FFFFFF",  
                        "inverse-primary": "\#c6c6c6",  
                        "on-primary-fixed-variant": "\#474747",  
                        "on-primary": "\#ffffff",  
                        "secondary-fixed": "\#e2e2e2",  
                        "tertiary-container": "\#1b1b1b",  
                        "surface-container-highest": "\#e2e2e2",  
                        "secondary": "\#5d5f5f",  
                        "primary-container": "\#1b1b1b",  
                        "surface-dim": "\#dadada",  
                        "on-secondary": "\#ffffff",  
                        "secondary-fixed-dim": "\#c6c6c7",  
                        "primary-fixed-dim": "\#c6c6c6",  
                        "outline-variant": "\#cfc4c5",  
                        "on-tertiary-fixed": "\#1b1b1b",  
                        "tertiary": "\#000000",  
                        "on-tertiary-fixed-variant": "\#474747",  
                        "on-error": "\#ffffff",  
                        "border-heavy": "\#000000",  
                        "on-secondary-container": "\#616363",  
                        "on-background": "\#1b1b1b",  
                        "primary-fixed": "\#e2e2e2",  
                        "tertiary-fixed-dim": "\#c6c6c6",  
                        "surface-bright": "\#f9f9f9",  
                        "on-surface": "\#1b1b1b",  
                        "surface-tint": "\#5e5e5e",  
                        "on-error-container": "\#93000a",  
                        "on-tertiary": "\#ffffff",  
                        "secondary-container": "\#dfe0e0",  
                        "surface-variant": "\#e2e2e2",  
                        "on-secondary-fixed": "\#1a1c1c",  
                        "surface": "\#f9f9f9",  
                        "on-surface-variant": "\#4c4546"  
                    },  
                    "borderRadius": {  
                        "DEFAULT": "0px",  
                        "lg": "0px",  
                        "xl": "0px",  
                        "full": "0px"  
                    },  
                    "spacing": {  
                        "gutter": "24px",  
                        "border-thick": "4px",  
                        "margin-page": "32px",  
                        "shadow-lg": "8px",  
                        "border-thin": "2px",  
                        "shadow-sm": "2px",  
                        "shadow-md": "4px",  
                        "unit": "4px"  
                    },  
                    "fontFamily": {  
                        "headline-lg": \["Space Grotesk"\],  
                        "body-lg": \["Plus Jakarta Sans"\],  
                        "headline-md": \["Space Grotesk"\],  
                        "label-sm": \["Plus Jakarta Sans"\],  
                        "display-hero": \["Space Grotesk"\],  
                        "headline-lg-mobile": \["Space Grotesk"\],  
                        "body-md": \["Plus Jakarta Sans"\]  
                    },  
                    "fontSize": {  
                        "headline-lg": \["72px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                        "body-lg": \["18px", {"lineHeight": "1.5", "fontWeight": "700"}\],  
                        "headline-md": \["32px", {"lineHeight": "1.1", "letterSpacing": "-0.01em", "fontWeight": "900"}\],  
                        "label-sm": \["12px", {"lineHeight": "1.0", "letterSpacing": "0.1em", "fontWeight": "900"}\],  
                        "display-hero": \["120px", {"lineHeight": "0.8", "letterSpacing": "-0.05em", "fontWeight": "900"}\],  
                        "headline-lg-mobile": \["48px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                        "body-md": \["16px", {"lineHeight": "1.5", "fontWeight": "700"}\]  
                    }  
                },  
            },  
        }  
    \</script\>  
\<style\>  
        .material-symbols-outlined {  
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;  
        }  
        .neo-shadow {  
            box-shadow: 8px 8px 0px 0px \#000000;  
        }  
        .neo-shadow-sm {  
            box-shadow: 4px 4px 0px 0px \#000000;  
        }  
        .neo-shadow-xs {  
            box-shadow: 2px 2px 0px 0px \#000000;  
        }  
        .bg-grid {  
            background-image:   
                linear-gradient(to right, rgba(0,0,0,0.05) 1px, transparent 1px),  
                linear-gradient(to bottom, rgba(0,0,0,0.05) 1px, transparent 1px);  
            background-size: 24px 24px;  
        }  
        .btn-press:active {  
            transform: translate(4px, 4px);  
            box-shadow: none;  
        }  
        .btn-press:hover {  
            transform: translate(2px, 2px);  
            box-shadow: 2px 2px 0px 0px \#000000;  
        }  
        .scrollbar-hide::-webkit-scrollbar {  
            display: none;  
        }  
    \</style\>  
\<style\>  
  /\* Custom Neo-Brutalist Scrollbar Styling \*/  
  ::-webkit-scrollbar {  
    width: 16px;  
    height: 16px;  
  }  
  ::-webkit-scrollbar-track {  
    background: \#ffffff;  
    border: 4px solid \#000000;  
  }  
  ::-webkit-scrollbar-thumb {  
    background: \#000000;  
    border: 0px;  
  }  
  ::-webkit-scrollbar-corner {  
    background: \#ffffff;  
    border: 4px solid \#000000;  
  }  
  /\* Firefox support \*/  
  \* {  
    scrollbar-width: auto;  
    scrollbar-color: \#000000 \#ffffff;  
  }  
\</style\>\</head\>  
\<body class="bg-background text-ink-primary font-body-md h-screen overflow-auto scrollbar-thin scrollbar-thumb-black scrollbar-track-white border-black"\>  
\<div class="flex h-full"\>  
\<\!-- SideNavBar \--\>  
\<aside class="flex flex-col h-full p-gutter gap-4 bg-surface w-64 border-r-4 border-black shadow-solid shadow-lg z-30"\>  
\<div class="mb-8"\>  
\<a class="hover:opacity-80 transition-opacity" href="{{DATA:SCREEN:SCREEN\_24}}"\>  
\<h1 class="font-headline-md text-headline-md font-black text-ink-primary"\>ResearchRadar\</h1\>  
\</a\>  
\<p class="text-xs font-bold tracking-widest uppercase opacity-60"\>AI/ML Tracker\</p\>  
\</div\>  
\<nav class="flex flex-col gap-2 flex-grow"\>  
\<\!-- Dashboard \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none active:translate-x-shadow-md active:translate-y-shadow-md active:shadow-none font-body-md" href="{{DATA:SCREEN:SCREEN\_55}}"\>  
\<span class="material-symbols-outlined"\>dashboard\</span\>  
                    Dashboard  
                \</a\>  
\<\!-- Papers \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none active:translate-x-shadow-md active:translate-y-shadow-md active:shadow-none font-body-md" href="{{DATA:SCREEN:SCREEN\_47}}"\>  
\<span class="material-symbols-outlined"\>description\</span\>  
                    Papers  
                \</a\>  
\<\!-- Search \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none active:translate-x-shadow-md active:translate-y-shadow-md active:shadow-none font-body-md" href="{{DATA:SCREEN:SCREEN\_39}}"\>  
\<span class="material-symbols-outlined"\>search\</span\>  
                    Search  
                \</a\>  
\<\!-- Ask a Paper (ACTIVE) \--\>  
\<a class="flex items-center gap-3 p-3 bg-primary text-on-primary border-2 border-black translate-x-shadow-sm translate-y-shadow-sm shadow-none font-body-md" href="{{DATA:SCREEN:SCREEN\_48}}"\>  
\<span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;"\>chat\_bubble\</span\>  
                    Ask a Paper  
                \</a\>  
\<\!-- Pipeline \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none active:translate-x-shadow-md active:translate-y-shadow-md active:shadow-none font-body-md" href="{{DATA:SCREEN:SCREEN\_59}}"\>  
\<span class="material-symbols-outlined"\>account\_tree\</span\>  
                    Pipeline  
                \</a\>  
\<\!-- Queries \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none active:translate-x-shadow-md active:translate-y-shadow-md active:shadow-none font-body-md" href="{{DATA:SCREEN:SCREEN\_45}}"\>  
\<span class="material-symbols-outlined"\>query\_stats\</span\>  
                    Queries  
                \</a\>  
\</nav\>  
\<a class="block w-full" href="{{DATA:SCREEN:SCREEN\_15}}"\>  
\<button class="w-full bg-primary text-on-primary p-4 border-4 border-black neo-shadow-sm btn-press uppercase font-black tracking-tighter"\>  
                New Analysis  
            \</button\>  
\</a\>  
\<div class="mt-4 flex items-center gap-3 p-2 border-t-2 border-black pt-4"\>  
\<div class="w-10 h-10 border-2 border-black bg-white flex items-center justify-center"\>  
\<span class="material-symbols-outlined"\>person\</span\>  
\</div\>  
\<div class="flex flex-col"\>  
\<span class="text-xs font-black"\>DR. ARCHIVE\</span\>  
\<span class="text-\[10px\] opacity-60"\>ADMIN STATUS\</span\>  
\</div\>  
\</div\>  
\</aside\>  
\<\!-- Main Content Canvas \--\>  
\<main class="flex-grow flex flex-col h-full bg-background bg-grid relative overflow-hidden"\>  
\<\!-- Top Header Area \--\>  
\<header class="flex items-center justify-between px-gutter py-6 border-b-4 border-black bg-surface z-20"\>  
\<div class="flex flex-col"\>  
\<h2 class="font-headline-lg text-headline-lg font-black leading-none uppercase"\>ASK A PAPER\</h2\>  
\<p class="font-bold text-sm tracking-tighter mt-1"\>INTERROGATING NEURAL ARCHITECTURES VIA AGENTIC REASONING\</p\>  
\</div\>  
\<div class="flex gap-4"\>  
\<button class="p-2 border-2 border-black bg-white neo-shadow-xs btn-press"\>  
\<span class="material-symbols-outlined"\>notifications\</span\>  
\</button\>  
\<button class="p-2 border-2 border-black bg-white neo-shadow-xs btn-press"\>  
\<span class="material-symbols-outlined"\>settings\</span\>  
\</button\>  
\</div\>  
\</header\>  
\<\!-- Selection Bar \--\>  
\<section class="p-gutter border-b-4 border-black bg-white/80 backdrop-blur-sm z-10"\>  
\<div class="max-w-4xl flex gap-4 items-end"\>  
\<div class="flex-grow"\>  
\<label class="block text-\[10px\] font-black uppercase mb-1 tracking-widest"\>Active Document Source\</label\>  
\<div class="relative"\>  
\<select class="w-full appearance-none bg-white border-2 border-black p-3 font-bold pr-10 focus:ring-0 focus:border-black neo-shadow-xs"\>  
\<option\>Attention Is All You Need (Vaswani et al., 2017)\</option\>  
\<option\>Large Language Models are Zero-Shot Reasoners (Kojima et al., 2022)\</option\>  
\<option\>Direct Preference Optimization (Rafailov et al., 2023)\</option\>  
\<option\>FlashAttention: Fast and Memory-Efficient Exact Attention (Dao et al., 2022)\</option\>  
\</select\>  
\<span class="material-symbols-outlined absolute right-3 top-3 pointer-events-none"\>expand\_more\</span\>  
\</div\>  
\</div\>  
\<button class="bg-black text-white px-6 py-3 border-2 border-black neo-shadow-xs btn-press font-black text-sm uppercase flex items-center gap-2"\>  
\<span class="material-symbols-outlined text-sm"\>sync\</span\>  
                        Re-index  
                    \</button\>  
\</div\>  
\</section\>  
\<\!-- Content Area Split \--\>  
\<div class="flex flex-grow overflow-hidden"\>  
\<\!-- Chat Window \--\>  
\<div class="flex-grow flex flex-col p-gutter overflow-y-auto scrollbar-hide gap-8 pb-32"\>  
\<\!-- System Message \--\>  
\<div class="flex flex-col items-start max-w-2xl"\>  
\<div class="bg-white border-4 border-black p-6 neo-shadow"\>  
\<p class="font-body-md"\>PAPER INDEXED SUCCESSFULLY. \<br\>\<br\>I have parsed the document "Attention Is All You Need". I can explain the Transformer architecture, the Scaled Dot-Product Attention mechanism, and the positional encoding strategies described. What would you like to explore?\</p\>  
\</div\>  
\<span class="text-\[10px\] font-black mt-3 ml-1 uppercase opacity-50"\>RADAR-CORE // 09:41:02\</span\>  
\</div\>  
\<\!-- User Message \--\>  
\<div class="flex flex-col items-end self-end max-w-2xl"\>  
\<div class="bg-primary text-on-primary border-4 border-black p-6 neo-shadow"\>  
\<p class="font-body-md italic text-white"\>"Explain the core advantage of Multi-Head Attention over a single large attention head as defined in Section 3.2.2."\</p\>  
\</div\>  
\<span class="text-\[10px\] font-black mt-3 mr-1 uppercase opacity-50"\>USER\_RESEARCHER // 09:42:15\</span\>  
\</div\>  
\<\!-- Assistant Response \--\>  
\<div class="flex flex-col items-start max-w-2xl"\>  
\<div class="bg-white border-4 border-black p-6 neo-shadow"\>  
\<h4 class="font-black border-b-2 border-black pb-2 mb-4 uppercase tracking-tighter"\>TECHNICAL BREAKDOWN: SECTION 3.2.2\</h4\>  
\<p class="font-body-md mb-4 leading-relaxed"\>Multi-head attention allows the model to jointly attend to information from different representation subspaces at different positions. With a single attention head, averaging inhibits this.\</p\>  
\<ul class="space-y-3"\>  
\<li class="flex gap-2"\>  
\<span class="font-black"\>01.\</span\>  
\<span class=""\>Each head ($h=8$) operates on reduced dimensions ($d\_k \= d\_{model}/h \= 64$).\</span\>  
\</li\>  
\<li class="flex gap-2"\>  
\<span class="font-black"\>02.\</span\>  
\<span class=""\>Total computational cost is similar to single-head attention with full dimensionality.\</span\>  
\</li\>  
\<li class="flex gap-2"\>  
\<span class="font-black"\>03.\</span\>  
\<span class=""\>Enables capturing diverse linguistic relationships (syntax vs. semantics) simultaneously.\</span\>  
\</li\>  
\</ul\>  
\</div\>  
\<span class="text-\[10px\] font-black mt-3 ml-1 uppercase opacity-50"\>RADAR-CORE // 09:42:18\</span\>  
\</div\>  
\<\!-- User Message 2 \--\>  
\<div class="flex flex-col items-end self-end max-w-2xl"\>  
\<div class="bg-primary text-on-primary border-4 border-black p-6 neo-shadow"\>  
\<p class="font-body-md italic text-white"\>"Show me the formula for the Scaled Dot-Product Attention."\</p\>  
\</div\>  
\<span class="text-\[10px\] font-black mt-3 mr-1 uppercase opacity-50"\>USER\_RESEARCHER // 09:43:00\</span\>  
\</div\>  
\<\!-- Assistant Response 2 \--\>  
\<div class="flex flex-col items-start max-w-2xl"\>  
\<div class="bg-white border-4 border-black p-6 neo-shadow w-full"\>  
\<div class="bg-surface-container border-2 border-black p-4 mb-4 font-mono text-center neo-shadow-xs"\>  
                                Attention(Q, K, V) \= softmax( (QK\<sup\>T\</sup\>) / √d\<sub\>k\</sub\> ) V  
                            \</div\>  
\<p class="text-sm"\>The scaling factor 1/√d\<sub\>k\</sub\> is critical for preventing extremely small gradients in the softmax function during training when d\<sub\>k\</sub\> is large.\</p\>  
\</div\>  
\<span class="text-\[10px\] font-black mt-3 ml-1 uppercase opacity-50"\>RADAR-CORE // 09:43:05\</span\>  
\</div\>  
\</div\>  
\<\!-- Right Sidebar Context \--\>  
\<aside class="w-96 border-l-4 border-black bg-surface p-6 overflow-y-auto hidden xl:block"\>  
\<div class="flex flex-col gap-6"\>  
\<div class="border-4 border-black bg-white p-4 neo-shadow-sm"\>  
\<h3 class="font-black text-sm uppercase tracking-widest border-b-2 border-black pb-2 mb-4"\>PAPER CONTEXT\</h3\>  
\<div class="flex flex-col gap-4"\>  
\<div\>  
\<span class="text-\[10px\] font-black opacity-50 uppercase"\>Title\</span\>  
\<p class="font-black text-lg leading-tight uppercase mt-1"\>Attention Is All You Need\</p\>  
\</div\>  
\<div\>  
\<span class="text-\[10px\] font-black opacity-50 uppercase"\>Authors\</span\>  
\<p class="text-sm font-bold mt-1"\>Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin\</p\>  
\</div\>  
\<div\>  
\<span class="text-\[10px\] font-black opacity-50 uppercase"\>Abstract Summary\</span\>  
\<p class="text-xs font-medium leading-relaxed mt-1 opacity-80 italic"\>The dominant sequence transduction models are based on complex recurrent or convolutional neural networks. We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely.\</p\>  
\</div\>  
\<div class="grid grid-cols-2 gap-2 mt-2"\>  
\<div class="border-2 border-black p-2 bg-secondary-container text-center"\>  
\<span class="block text-\[8px\] font-black uppercase"\>Citations\</span\>  
\<span class="text-lg font-black tracking-tighter"\>104k+\</span\>  
\</div\>  
\<div class="border-2 border-black p-2 bg-secondary-container text-center"\>  
\<span class="block text-\[8px\] font-black uppercase"\>Year\</span\>  
\<span class="text-lg font-black tracking-tighter"\>2017\</span\>  
\</div\>  
\</div\>  
\</div\>  
\</div\>  
\<div class="border-4 border-black bg-white p-4 neo-shadow-sm"\>  
\<h3 class="font-black text-sm uppercase tracking-widest border-b-2 border-black pb-2 mb-4"\>KEY TERMINOLOGY\</h3\>  
\<div class="flex flex-wrap gap-2"\>  
\<span class="bg-black text-white px-2 py-1 text-\[10px\] font-black uppercase"\>Self-Attention\</span\>  
\<span class="border-2 border-black px-2 py-1 text-\[10px\] font-black uppercase"\>Enc-Dec\</span\>  
\<span class="border-2 border-black px-2 py-1 text-\[10px\] font-black uppercase"\>Positional\</span\>  
\<span class="bg-black text-white px-2 py-1 text-\[10px\] font-black uppercase"\>Multi-Head\</span\>  
\<span class="border-2 border-black px-2 py-1 text-\[10px\] font-black uppercase"\>LayerNorm\</span\>  
\<span class="border-2 border-black px-2 py-1 text-\[10px\] font-black uppercase"\>Softmax\</span\>  
\</div\>  
\</div\>  
\<div class="relative h-48 border-4 border-black bg-white neo-shadow-sm overflow-hidden"\>  
\<img class="w-full h-full object-cover" data-alt="A highly detailed architectural diagram of a Transformer neural network in a stark, neo-brutalist technical drawing style. Heavy black lines, bold sans-serif labels like ENCODER and DECODER, and geometric shapes represent the attention blocks and feed-forward layers. The background is a clean white with a subtle dot grid texture, and the overall vibe is a 1980s computer manual illustration." src="https://lh3.googleusercontent.com/aida-public/AB6AXuAx81D564yjaRTHvAbJtgvwyTMr3JxwBwmxhA-fRbY0c79NyxQtcthuKkHVD89aFxvzWCuK6AbGmfukMSGpob\_m9B87SUrcyYj62Yv7mbIpl4J3r8u1DSzHcYTgfB11ktrgJXj606Fv5hJzOH\_8wms1Wq3vK0u2wfSKvaV8hbZuiHecc7SK2E5zH\_tqdELj-HDjjHXR\_VjqaQSvjijoJ1soZtfMhUfTvgYINmWWiT6yJKKtlvy8-yHb"\>  
\</div\>  
\</div\>  
\</aside\>  
\</div\>  
\<\!-- Chat Input Area \--\>  
\<footer class="absolute bottom-0 left-0 right-0 p-gutter bg-white/95 border-t-4 border-black z-30"\>  
\<div class="max-w-5xl mx-auto flex gap-4"\>  
\<div class="flex-grow relative group"\>  
\<input class="w-full border-4 border-black p-4 font-black uppercase tracking-tight placeholder:opacity-40 focus:ring-0 focus:border-black neo-shadow-sm group-focus-within:translate-y-\[-2px\] transition-transform" placeholder="ASK A SPECIFIC QUESTION ABOUT THIS PAPER..." type="text"\>  
\</div\>  
\<button class="bg-black text-white px-10 py-4 border-4 border-black neo-shadow-sm btn-press flex items-center gap-3 font-black uppercase"\>  
\<span class=""\>SEND\</span\>  
\<span class="material-symbols-outlined"\>send\</span\>  
\</button\>  
\</div\>  
\<div class="max-w-5xl mx-auto flex justify-between mt-2 px-1"\>  
\<span class="text-\[8px\] font-black opacity-30 uppercase tracking-\[0.3em\]"\>ENCRYPTED CHANNEL SECURED\</span\>  
\<span class="text-\[8px\] font-black opacity-30 uppercase tracking-\[0.3em\]"\>MODEL: RADAR-X-REASONER-1.0\</span\>  
\</div\>  
\</footer\>  
\</main\>  
\</div\>  
\<\!-- Micro-interaction script \--\>  
\<script\>  
        document.querySelectorAll('.btn-press').forEach(button \=\> {  
            button.addEventListener('mousedown', () \=\> {  
                button.style.boxShadow \= 'none';  
                button.style.transform \= 'translate(4px, 4px)';  
            });  
            button.addEventListener('mouseup', () \=\> {  
                button.style.boxShadow \= '';  
                button.style.transform \= '';  
            });  
            button.addEventListener('mouseleave', () \=\> {  
                button.style.boxShadow \= '';  
                button.style.transform \= '';  
            });  
        });  
    \</script\>

\</body\>\</html\>

\<\!-- Pipeline | Retro Style \[Interactive\] \- Verified \--\>  
\<\!DOCTYPE html\>\<html class="light" lang="en"\>\<head\>\</head\>\<body class="bg-background text-ink-primary font-body-md"\>\`\`\`html

\<meta charset="utf-8"\>  
\<meta content="width=device-width, initial-scale=1.0" name="viewport"\>  
\<title\>ResearchRadar | Pipeline\</title\>  
\<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"\>\</script\>  
\<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700;800;900\&amp;family=Plus+Jakarta+Sans:wght@400;500;600;700;800\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<script id="tailwind-config"\>  
        tailwind.config \= {  
            darkMode: "class",  
            theme: {  
                extend: {  
                    "colors": {  
                        "on-primary-container": "\#848484",  
                        "primary-fixed": "\#e2e2e2",  
                        "on-primary-fixed": "\#1b1b1b",  
                        "on-error-container": "\#93000a",  
                        "on-secondary": "\#ffffff",  
                        "secondary-fixed": "\#e2e2e2",  
                        "on-secondary-fixed-variant": "\#454747",  
                        "error": "\#ba1a1a",  
                        "error-container": "\#ffdad6",  
                        "surface-container-lowest": "\#ffffff",  
                        "surface-main": "\#FFFFFF",  
                        "surface-tint": "\#5e5e5e",  
                        "on-primary": "\#ffffff",  
                        "primary": "\#000000",  
                        "inverse-surface": "\#303030",  
                        "on-primary-fixed-variant": "\#474747",  
                        "on-secondary-fixed": "\#1a1c1c",  
                        "ink-primary": "\#000000",  
                        "outline-variant": "\#cfc4c5",  
                        "shadow-solid": "\#000000",  
                        "outline": "\#7e7576",  
                        "background": "\#f9f9f9",  
                        "secondary": "\#5d5f5f",  
                        "secondary-container": "\#dfe0e0",  
                        "on-surface": "\#1b1b1b",  
                        "surface-bright": "\#f9f9f9",  
                        "tertiary-fixed-dim": "\#c6c6c6",  
                        "on-background": "\#1b1b1b",  
                        "on-tertiary-fixed-variant": "\#474747",  
                        "on-surface-variant": "\#4c4546",  
                        "on-error": "\#ffffff",  
                        "secondary-fixed-dim": "\#c6c6c7",  
                        "surface": "\#f9f9f9",  
                        "surface-dim": "\#dadada",  
                        "inverse-on-surface": "\#f1f1f1",  
                        "tertiary-fixed": "\#e2e2e2",  
                        "surface-container-highest": "\#e2e2e2",  
                        "on-secondary-container": "\#616363",  
                        "surface-container-high": "\#e8e8e8",  
                        "primary-fixed-dim": "\#c6c6c6",  
                        "surface-container": "\#eeeeee",  
                        "tertiary-container": "\#1b1b1b",  
                        "ink-inverse": "\#FFFFFF",  
                        "on-tertiary-fixed": "\#1b1b1b",  
                        "surface-container-low": "\#f3f3f3",  
                        "primary-container": "\#1b1b1b",  
                        "on-tertiary-container": "\#848484",  
                        "inverse-primary": "\#c6c6c6",  
                        "border-heavy": "\#000000",  
                        "surface-variant": "\#e2e2e2",  
                        "tertiary": "\#000000",  
                        "on-tertiary": "\#ffffff"  
                    },  
                    "borderRadius": {  
                        "DEFAULT": "0.25rem",  
                        "lg": "0.5rem",  
                        "xl": "0.75rem",  
                        "full": "9999px"  
                    },  
                    "spacing": {  
                        "unit": "4px",  
                        "shadow-md": "4px",  
                        "border-thin": "2px",  
                        "gutter": "24px",  
                        "border-thick": "4px",  
                        "margin-page": "32px",  
                        "shadow-lg": "8px",  
                        "shadow-sm": "2px"  
                    },  
                    "fontFamily": {  
                        "display-hero": \["Space Grotesk"\],  
                        "headline-lg": \["Space Grotesk"\],  
                        "headline-lg-mobile": \["Space Grotesk"\],  
                        "body-md": \["Plus Jakarta Sans"\],  
                        "label-sm": \["Plus Jakarta Sans"\],  
                        "headline-md": \["Space Grotesk"\],  
                        "body-lg": \["Plus Jakarta Sans"\]  
                    },  
                    "fontSize": {  
                        "display-hero": \["120px", {"lineHeight": "0.8", "letterSpacing": "-0.05em", "fontWeight": "900"}\],  
                        "headline-lg": \["72px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                        "headline-lg-mobile": \["48px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                        "body-md": \["16px", {"lineHeight": "1.5", "fontWeight": "700"}\],  
                        "label-sm": \["12px", {"lineHeight": "1.0", "letterSpacing": "0.1em", "fontWeight": "900"}\],  
                        "headline-md": \["32px", {"lineHeight": "1.1", "letterSpacing": "-0.01em", "fontWeight": "900"}\],  
                        "body-lg": \["18px", {"lineHeight": "1.5", "fontWeight": "700"}\]  
                    }  
                },  
            },  
        }  
    \</script\>  
\<style\>  
        .neo-shadow-lg { box-shadow: 8px 8px 0px 0px \#000000; }  
        .neo-shadow-md { box-shadow: 4px 4px 0px 0px \#000000; }  
        .neo-shadow-sm { box-shadow: 2px 2px 0px 0px \#000000; }  
          
        .neo-btn-press:active {  
            transform: translate(4px, 4px);  
            box-shadow: none;  
        }

        .material-symbols-outlined {  
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;  
            vertical-align: middle;  
        }

        /\* Brutalist Scrollbar \*/  
        ::-webkit-scrollbar { width: 12px; }  
        ::-webkit-scrollbar-track { background: \#f9f9f9; border-left: 2px solid \#000; }  
        ::-webkit-scrollbar-thumb { background: \#000; border: 2px solid \#f9f9f9; }

        .pipeline-grid {  
            display: grid;  
            grid-template-columns: 260px 1fr;  
        }  
    \</style\>  
\<div class="pipeline-grid min-h-screen"\>  
\<\!-- SideNavBar Navigation Shell \--\>  
\<aside class="flex flex-col h-full p-gutter gap-4 bg-surface border-r-border-thick border-black neo-shadow-lg z-20"\>  
\<div class="mb-8"\>  
\<h1 class="font-headline-md text-headline-md font-black text-ink-primary"\>\<a class="hover:opacity-80 transition-opacity" href="{{DATA:SCREEN:SCREEN\_24}}"\>ResearchRadar\</a\>\</h1\>  
\<p class="text-secondary font-label-sm tracking-tighter"\>AI/ML TRACKER\</p\>  
\</div\>  
\<nav class="flex flex-col gap-3 flex-grow"\>  
\<\!-- Dashboard \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none font-body-md" href="{{DATA:SCREEN:SCREEN\_55}}"\>  
\<span class="material-symbols-outlined" data-icon="dashboard"\>dashboard\</span\>  
\<span class=""\>Dashboard\</span\>  
\</a\>  
\<\!-- Papers \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none font-body-md" href="{{DATA:SCREEN:SCREEN\_47}}"\>  
\<span class="material-symbols-outlined" data-icon="description"\>description\</span\>  
\<span class=""\>Papers\</span\>  
\</a\>  
\<\!-- Search \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none font-body-md" href="{{DATA:SCREEN:SCREEN\_39}}"\>  
\<span class="material-symbols-outlined" data-icon="search"\>search\</span\>  
\<span class=""\>Search\</span\>  
\</a\>  
\<\!-- Ask a Paper \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none font-body-md" href="{{DATA:SCREEN:SCREEN\_48}}"\>  
\<span class="material-symbols-outlined" data-icon="chat\_bubble"\>chat\_bubble\</span\>  
\<span class=""\>Ask a Paper\</span\>  
\</a\>  
\<\!-- Pipeline \- ACTIVE STATE \--\>  
\<a class="bg-primary text-on-primary border-border-thin border-black translate-x-shadow-sm translate-y-shadow-sm shadow-none flex items-center gap-3 p-3 font-body-md" href="{{DATA:SCREEN:SCREEN\_59}}"\>  
\<span class="material-symbols-outlined" data-icon="account\_tree"\>account\_tree\</span\>  
\<span class=""\>Pipeline\</span\>  
\</a\>  
\<\!-- Queries \--\>  
\<a class="flex items-center gap-3 p-3 text-ink-primary hover:bg-secondary-container transition-all hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none font-body-md" href="{{DATA:SCREEN:SCREEN\_45}}"\>  
\<span class="material-symbols-outlined" data-icon="query\_stats"\>query\_stats\</span\>  
\<span class=""\>Queries\</span\>  
\</a\>  
\</nav\>  
\<div class="mt-auto border-t-border-thin border-black pt-4"\>  
\<a class="w-full bg-primary text-on-primary font-bold py-4 border-border-thick border-black neo-shadow-md neo-btn-press flex items-center justify-center gap-2 transition-all" href="{{DATA:SCREEN:SCREEN\_15}}"\>\<span class="material-symbols-outlined"\>add\_circle\</span\>New Analysis\</a\>  
\</div\>  
\</aside\>  
\<\!-- Main Content Area \--\>  
\<main class="relative"\>  
\<\!-- TopAppBar \--\>  
\<header class="flex items-center justify-between px-gutter py-4 w-full sticky top-0 z-50 bg-surface border-b-border-thick border-black neo-shadow-md"\>  
\<div class="flex items-center gap-2"\>  
\<span class="material-symbols-outlined text-3xl"\>account\_tree\</span\>  
\<h2 class="font-headline-md text-headline-md font-black"\>Pipeline Control\</h2\>  
\</div\>  
\<div class="flex items-center gap-6"\>  
\<div class="relative hidden md:block"\>  
\<input class="w-64 bg-white border-border-thick border-black px-4 py-2 focus:neo-shadow-md outline-none transition-all" placeholder="Search systems..." type="text"\>  
\<span class="material-symbols-outlined absolute right-3 top-1/2 \-translate-y-1/2"\>search\</span\>  
\</div\>  
\<div class="flex gap-4"\>  
\<button class="material-symbols-outlined p-2 hover:bg-secondary-container transition-colors"\>notifications\</button\>  
\<button class="material-symbols-outlined p-2 hover:bg-secondary-container transition-colors"\>settings\</button\>  
\<div class="w-10 h-10 bg-black border-border-thin border-white flex items-center justify-center"\>  
\<span class="material-symbols-outlined text-white"\>person\</span\>  
\</div\>  
\</div\>  
\</div\>  
\</header\>  
\<\!-- Canvas \--\>  
\<div class="p-gutter space-y-8 max-w-7xl mx-auto"\>  
\<\!-- Action Grid \--\>  
\<section class="grid grid-cols-1 md:grid-cols-2 gap-gutter"\>  
\<\!-- Run Ingestion Card \--\>  
\<div class="bg-white border-border-thick border-black p-8 neo-shadow-lg flex flex-col justify-between group hover:-translate-y-1 transition-transform"\>  
\<div\>  
\<div class="flex justify-between items-start mb-6"\>  
\<span class="material-symbols-outlined text-5xl"\>cloud\_download\</span\>  
\<span class="bg-black text-white px-3 py-1 font-label-sm uppercase"\>system\_01\</span\>  
\</div\>  
\<h3 class="font-headline-md text-headline-md mb-2"\>Run Ingestion\</h3\>  
\<p class="text-secondary font-body-md mb-8"\>Trigger a full fetch from ArXiv, BioRxiv, and internal storage. Syncs latest metadata and downloads PDFs for vectorization.\</p\>  
\</div\>  
\<button class="w-full bg-primary text-on-primary py-5 border-border-thick border-black neo-shadow-md neo-btn-press text-xl font-black uppercase flex items-center justify-center gap-3"\>  
\<span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;"\>play\_arrow\</span\>  
                            EXECUTE SEQUENCE  
                        \</button\>  
\</div\>  
\<\!-- Repair Summaries Card \--\>  
\<div class="bg-white border-border-thick border-black p-8 neo-shadow-lg flex flex-col justify-between group hover:-translate-y-1 transition-transform"\>  
\<div\>  
\<div class="flex justify-between items-start mb-6"\>  
\<span class="material-symbols-outlined text-5xl"\>auto\_fix\_high\</span\>  
\<span class="bg-black text-white px-3 py-1 font-label-sm uppercase"\>worker\_04\</span\>  
\</div\>  
\<h3 class="font-headline-md text-headline-md mb-2"\>Repair Summaries\</h3\>  
\<p class="text-secondary font-body-md mb-8"\>Identify and re-generate malformed or hallucinated AI summaries. Uses GPT-4o for validation of existing indices.\</p\>  
\</div\>  
\<button class="w-full bg-white text-black py-5 border-border-thick border-black neo-shadow-md neo-btn-press text-xl font-black uppercase flex items-center justify-center gap-3"\>  
\<span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;"\>build\</span\>  
                            START REPAIR  
                        \</button\>  
\</div\>  
\</section\>  
\<\!-- Pipeline Status Ticker \--\>  
\<section class="bg-primary text-on-primary border-border-thick border-black p-4 flex items-center gap-8 overflow-hidden whitespace-nowrap"\>  
\<span class="font-black text-xl uppercase italic"\>Live Pipeline Stream:\</span\>  
\<div class="flex gap-12 animate-marquee"\>  
\<span class="font-mono text-sm"\>\[LOG-219\] VECTORIZING "Attention is All You Need"...\</span\>  
\<span class="font-mono text-sm"\>\[LOG-220\] EXTRACTING METADATA...\</span\>  
\<span class="font-mono text-sm"\>\[LOG-221\] SUMMARY GEN COMPLETED (99.2% confidence)...\</span\>  
\<span class="font-mono text-sm"\>\[LOG-222\] CACHE INVALIDATED FOR "Llama 3"...\</span\>  
\<span class="font-mono text-sm"\>\[LOG-219\] VECTORIZING "Attention is All You Need"...\</span\>  
\<span class="font-mono text-sm"\>\[LOG-220\] EXTRACTING METADATA...\</span\>  
\</div\>  
\</section\>  
\<\!-- Run History Table \--\>  
\<section class="bg-white border-border-thick border-black neo-shadow-lg overflow-hidden"\>  
\<div class="p-6 border-b-border-thick border-black flex justify-between items-center bg-surface-container"\>  
\<h4 class="font-headline-md text-2xl uppercase"\>Run History\</h4\>  
\<button class="font-bold flex items-center gap-2 border-border-thin border-black px-4 py-1 hover:bg-black hover:text-white transition-colors"\>  
\<span class="material-symbols-outlined text-lg"\>filter\_list\</span\>  
                            Filter  
                        \</button\>  
\</div\>  
\<div class="overflow-x-auto"\>  
\<table class="w-full text-left border-collapse"\>  
\<thead\>  
\<tr class="bg-surface-container-high"\>  
\<th class="p-4 border-b-border-thick border-r-border-thin border-black font-black uppercase text-sm"\>Sequence ID\</th\>  
\<th class="p-4 border-b-border-thick border-r-border-thin border-black font-black uppercase text-sm"\>Initiated\</th\>  
\<th class="p-4 border-b-border-thick border-r-border-thin border-black font-black uppercase text-sm"\>Operation\</th\>  
\<th class="p-4 border-b-border-thick border-r-border-thin border-black font-black uppercase text-sm"\>Papers\</th\>  
\<th class="p-4 border-b-border-thick border-black font-black uppercase text-sm"\>Status\</th\>  
\</tr\>  
\</thead\>  
\<tbody\>  
\<tr class="border-b-border-thin border-black hover:bg-surface-container-low transition-colors group cursor-pointer"\>  
\<td class="p-4 border-r-border-thin border-black font-mono"\>\#RR-9942\</td\>  
\<td class="p-4 border-r-border-thin border-black font-body-md"\>2023.10.24 14:22\</td\>  
\<td class="p-4 border-r-border-thin border-black font-bold uppercase tracking-tight"\>FULL\_INGESTION\</td\>  
\<td class="p-4 border-r-border-thin border-black"\>422\</td\>  
\<td class="p-4"\>  
\<span class="bg-black text-white px-4 py-1 font-black text-xs uppercase block text-center"\>COMPLETED\</span\>  
\</td\>  
\</tr\>  
\<tr class="border-b-border-thin border-black hover:bg-surface-container-low transition-colors group cursor-pointer"\>  
\<td class="p-4 border-r-border-thin border-black font-mono"\>\#RR-9941\</td\>  
\<td class="p-4 border-r-border-thin border-black font-body-md"\>2023.10.24 12:05\</td\>  
\<td class="p-4 border-r-border-thin border-black font-bold uppercase tracking-tight"\>REPAIR\_SUMMARIES\</td\>  
\<td class="p-4 border-r-border-thin border-black"\>18\</td\>  
\<td class="p-4"\>  
\<span class="bg-black text-white px-4 py-1 font-black text-xs uppercase block text-center"\>COMPLETED\</span\>  
\</td\>  
\</tr\>  
\<tr class="border-b-border-thin border-black hover:bg-surface-container-low transition-colors group cursor-pointer"\>  
\<td class="p-4 border-r-border-thin border-black font-mono"\>\#RR-9940\</td\>  
\<td class="p-4 border-r-border-thin border-black font-body-md"\>2023.10.23 23:59\</td\>  
\<td class="p-4 border-r-border-thin border-black font-bold uppercase tracking-tight"\>SCHEDULED\_FETCH\</td\>  
\<td class="p-4 border-r-border-thin border-black"\>1,054\</td\>  
\<td class="p-4"\>  
\<span class="bg-error text-white px-4 py-1 font-black text-xs uppercase block text-center"\>FAILED\</span\>  
\</td\>  
\</tr\>  
\<tr class="border-b-border-thin border-black hover:bg-surface-container-low transition-colors group cursor-pointer"\>  
\<td class="p-4 border-r-border-thin border-black font-mono"\>\#RR-9939\</td\>  
\<td class="p-4 border-r-border-thin border-black font-body-md"\>2023.10.23 09:12\</td\>  
\<td class="p-4 border-r-border-thin border-black font-bold uppercase tracking-tight"\>VECTOR\_REINDEX\</td\>  
\<td class="p-4 border-r-border-thin border-black"\>94,221\</td\>  
\<td class="p-4"\>  
\<span class="bg-black text-white px-4 py-1 font-black text-xs uppercase block text-center"\>COMPLETED\</span\>  
\</td\>  
\</tr\>  
\<tr class="hover:bg-surface-container-low transition-colors group cursor-pointer"\>  
\<td class="p-4 border-r-border-thin border-black font-mono"\>\#RR-9938\</td\>  
\<td class="p-4 border-r-border-thin border-black font-body-md"\>2023.10.22 18:45\</td\>  
\<td class="p-4 border-r-border-thin border-black font-bold uppercase tracking-tight"\>FULL\_INGESTION\</td\>  
\<td class="p-4 border-r-border-thin border-black"\>12\</td\>  
\<td class="p-4"\>  
\<span class="bg-black text-white px-4 py-1 font-black text-xs uppercase block text-center"\>COMPLETED\</span\>  
\</td\>  
\</tr\>  
\</tbody\>  
\</table\>  
\</div\>  
\</section\>  
\<\!-- Bento Widgets \--\>  
\<section class="grid grid-cols-1 md:grid-cols-3 gap-gutter"\>  
\<div class="bg-white border-border-thick border-black p-6 neo-shadow-md"\>  
\<h5 class="font-black uppercase text-sm mb-4"\>Pipeline Load\</h5\>  
\<div class="h-32 flex items-end gap-1"\>  
\<div class="bg-black w-full h-\[40%\]"\>\</div\>  
\<div class="bg-black w-full h-\[60%\]"\>\</div\>  
\<div class="bg-black w-full h-\[30%\]"\>\</div\>  
\<div class="bg-black w-full h-\[80%\]"\>\</div\>  
\<div class="bg-black w-full h-\[95%\]"\>\</div\>  
\<div class="bg-black w-full h-\[70%\]"\>\</div\>  
\<div class="bg-black w-full h-\[50%\]"\>\</div\>  
\</div\>  
\<p class="font-mono text-xs mt-4"\>CORE\_LOAD: 72% ACTIVE\</p\>  
\</div\>  
\<div class="bg-secondary-container border-border-thick border-black p-6 neo-shadow-md col-span-2 relative overflow-hidden"\>  
\<div class="relative z-10"\>  
\<h5 class="font-black uppercase text-sm mb-2"\>Storage Cluster Status\</h5\>  
\<div class="flex items-center gap-4 mt-6"\>  
\<div class="w-16 h-16 bg-white border-border-thick border-black flex items-center justify-center font-black text-2xl"\>98%\</div\>  
\<div\>  
\<div class="text-xl font-black uppercase tracking-tight"\>ssd\_cluster\_alpha\</div\>  
\<div class="text-secondary font-mono text-sm uppercase tracking-tighter"\>HEALTHY // 4.2TB FREE\</div\>  
\</div\>  
\</div\>  
\</div\>  
\<span class="material-symbols-outlined absolute \-right-4 \-bottom-4 text-\[120px\] opacity-10 rotate-12"\>database\</span\>  
\</div\>  
\</section\>  
\</div\>  
\</main\>  
\</div\>  
\<style\>  
        @keyframes marquee {  
            0% { transform: translateX(0); }  
            100% { transform: translateX(-50%); }  
        }  
        .animate-marquee {  
            display: inline-flex;  
            animation: marquee 30s linear infinite;  
        }  
    \</style\>  
\<script\>  
        // Micro-interaction for table rows  
        document.querySelectorAll('tr').forEach(row \=\> {  
            row.addEventListener('mousedown', () \=\> {  
                row.style.transform \= 'translate(2px, 2px)';  
            });  
            row.addEventListener('mouseup', () \=\> {  
                row.style.transform \= 'translate(0, 0)';  
            });  
        });  
          
        // Randomly update the load ticker for atmosphere  
        const logEntries \= \[  
            "\[LOG-230\] ENCRYPTING DATA PACKETS...",  
            "\[LOG-231\] OPTIMIZING QUERY CACHE...",  
            "\[LOG-232\] FLUSHING TEMP BUFFERS...",  
            "\[LOG-233\] SCRAPING NEW ENTRIES FROM HUB...",  
            "\[LOG-234\] CROSS-REFERENCING DOI INDICES..."  
        \];  
          
        const marquee \= document.querySelector('.animate-marquee');  
        if (marquee) {  
            setInterval(() \=\> {  
                const entry \= document.createElement('span');  
                entry.className \= 'font-mono text-sm';  
                entry.textContent \= logEntries\[Math.floor(Math.random() \* logEntries.length)\];  
                // Simulated logic: purely atmospheric addition in this context  
            }, 5000);  
        }  
    \</script\>  
\`\`\`

\</body\>\</html\>

\<\!-- Upload Paper | Retro Style \[Interactive\] \- Verified \--\>  
\<\!DOCTYPE html\>\<html lang="en"\>\<head\>  
\<meta charset="utf-8"\>  
\<meta content="width=device-width, initial-scale=1.0" name="viewport"\>  
\<title\>Upload Paper \- ResearchRadar\</title\>  
\<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"\>\</script\>  
\<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..900\&amp;family=Plus+Jakarta+Sans:ital,wght@0,200..800;1,200..800\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<script id="tailwind-config"\>  
        tailwind.config \= {  
            darkMode: "class",  
            theme: {  
                extend: {  
                    "colors": {  
                        "outline-variant": "\#cfc4c5",  
                        "primary-fixed": "\#e2e2e2",  
                        "on-tertiary-fixed-variant": "\#474747",  
                        "on-error-container": "\#93000a",  
                        "primary": "\#000000",  
                        "inverse-primary": "\#c6c6c6",  
                        "surface-dim": "\#dadada",  
                        "error-container": "\#ffdad6",  
                        "surface-main": "\#FFFFFF",  
                        "secondary": "\#5d5f5f",  
                        "tertiary-fixed": "\#e2e2e2",  
                        "surface-container-low": "\#f3f3f3",  
                        "on-surface": "\#1b1b1b",  
                        "surface-container-highest": "\#e2e2e2",  
                        "on-secondary-container": "\#616363",  
                        "tertiary-fixed-dim": "\#c6c6c6",  
                        "on-primary-fixed-variant": "\#474747",  
                        "error": "\#ba1a1a",  
                        "surface-bright": "\#f9f9f9",  
                        "on-primary": "\#ffffff",  
                        "on-secondary-fixed-variant": "\#454747",  
                        "tertiary-container": "\#1b1b1b",  
                        "inverse-surface": "\#303030",  
                        "outline": "\#7e7576",  
                        "secondary-container": "\#dfe0e0",  
                        "primary-fixed-dim": "\#c6c6c6",  
                        "on-primary-fixed": "\#1b1b1b",  
                        "background": "\#f9f9f9",  
                        "surface-container-lowest": "\#ffffff",  
                        "on-error": "\#ffffff",  
                        "primary-container": "\#1b1b1b",  
                        "surface-container-high": "\#e8e8e8",  
                        "surface-container": "\#eeeeee",  
                        "secondary-fixed-dim": "\#c6c6c7",  
                        "on-tertiary-container": "\#848484",  
                        "secondary-fixed": "\#e2e2e2",  
                        "surface-tint": "\#5e5e5e",  
                        "on-secondary": "\#ffffff",  
                        "surface": "\#f9f9f9",  
                        "tertiary": "\#000000",  
                        "surface-variant": "\#e2e2e2",  
                        "on-tertiary-fixed": "\#1b1b1b",  
                        "on-surface-variant": "\#4c4546",  
                        "shadow-solid": "\#000000",  
                        "ink-inverse": "\#FFFFFF",  
                        "on-primary-container": "\#848484",  
                        "inverse-on-surface": "\#f1f1f1",  
                        "on-secondary-fixed": "\#1a1c1c",  
                        "on-background": "\#1b1b1b",  
                        "ink-primary": "\#000000",  
                        "border-heavy": "\#000000",  
                        "on-tertiary": "\#ffffff"  
                    },  
                    "borderRadius": {  
                        "DEFAULT": "0px",  
                        "lg": "0px",  
                        "xl": "0px",  
                        "full": "9999px"  
                    },  
                    "spacing": {  
                        "margin-page": "32px",  
                        "shadow-md": "4px",  
                        "border-thin": "2px",  
                        "unit": "4px",  
                        "shadow-sm": "2px",  
                        "shadow-lg": "8px",  
                        "gutter": "24px",  
                        "border-thick": "4px"  
                    },  
                    "fontFamily": {  
                        "headline-lg-mobile": \["Space Grotesk"\],  
                        "headline-md": \["Space Grotesk"\],  
                        "display-hero": \["Space Grotesk"\],  
                        "label-sm": \["Plus Jakarta Sans"\],  
                        "headline-lg": \["Space Grotesk"\],  
                        "body-md": \["Plus Jakarta Sans"\],  
                        "body-lg": \["Plus Jakarta Sans"\]  
                    },  
                    "fontSize": {  
                        "headline-lg-mobile": \["48px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                        "headline-md": \["32px", {"lineHeight": "1.1", "letterSpacing": "-0.01em", "fontWeight": "900"}\],  
                        "display-hero": \["120px", {"lineHeight": "0.8", "letterSpacing": "-0.05em", "fontWeight": "900"}\],  
                        "label-sm": \["12px", {"lineHeight": "1.0", "letterSpacing": "0.1em", "fontWeight": "900"}\],  
                        "headline-lg": \["72px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                        "body-md": \["16px", {"lineHeight": "1.5", "fontWeight": "700"}\],  
                        "body-lg": \["18px", {"lineHeight": "1.5", "fontWeight": "700"}\]  
                    }  
                },  
            },  
        }  
    \</script\>  
\<style\>  
        .material-symbols-outlined {  
            font-variation-settings: 'FILL' 0, 'wght' 700, 'GRAD' 0, 'opsz' 48;  
        }  
        .shadow-solid-lg {  
            box-shadow: 8px 8px 0px 0px \#000000;  
        }  
        .shadow-solid-md {  
            box-shadow: 4px 4px 0px 0px \#000000;  
        }  
        .shadow-solid-sm {  
            box-shadow: 2px 2px 0px 0px \#000000;  
        }  
        input:focus {  
            box-shadow: 4px 4px 0px 0px \#000000;  
            outline: none;  
        }  
        .neo-button:active {  
            transform: translate(4px, 4px);  
            box-shadow: none \!important;  
        }  
        .neo-hover:hover {  
            transform: translate(-2px, \-2px);  
            box-shadow: 10px 10px 0px 0px \#000000;  
        }  
        .dashed-border {  
            background-image: url("data:image/svg+xml,%3csvg width='100%25' height='100%25' xmlns='http://www.w3.org/2000/svg'%3e%3crect width='100%25' height='100%25' fill='none' stroke='black' stroke-width='8' stroke-dasharray='16%2c 16' stroke-dashoffset='0' stroke-linecap='square'/%3e%3c/svg%3e");  
        }  
    \</style\>  
\<style\>  
        /\* Custom Neo-Brutalist Scrollbar \*/  
        ::-webkit-scrollbar {  
            width: 16px;  
            height: 16px;  
        }  
        ::-webkit-scrollbar-track {  
            background: \#ffffff;  
            border: 4px solid \#000000;  
        }  
        ::-webkit-scrollbar-thumb {  
            background: \#000000;  
            border: 0px;  
        }  
        ::-webkit-scrollbar-corner {  
            background: \#ffffff;  
            border: 4px solid \#000000;  
        }  
        /\* Firefox support \*/  
        \* {  
            scrollbar-width: auto;  
            scrollbar-color: \#000000 \#ffffff;  
        }  
    \</style\>\</head\>  
\<body class="bg-background text-ink-primary font-body-md overflow-auto scrollbar-thin scrollbar-thumb-black scrollbar-track-white border-black"\>  
\<div class="flex h-screen"\>  
\<\!-- SideNavBar \--\>  
\<aside class="flex flex-col h-full p-gutter gap-4 bg-surface dark:bg-surface-main h-screen w-64 border-r-border-thick border-border-heavy border-r-4 border-black shadow-solid shadow-lg z-20"\>  
\<div class="flex flex-col gap-1 mb-8"\>  
\<a class="hover:opacity-80 transition-opacity" href="{{DATA:SCREEN:SCREEN\_24}}"\>  
\<h1 class="font-headline-md text-headline-md font-black text-ink-primary dark:text-ink-inverse"\>ResearchRadar\</h1\>  
\</a\>  
\<p class="text-xs font-bold uppercase tracking-widest text-secondary"\>AI/ML Tracker\</p\>  
\</div\>  
\<nav class="flex-1 flex flex-col gap-3"\>  
\<a class="flex items-center gap-3 p-3 transition-all text-ink-primary hover:bg-secondary-container hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_55}}"\>  
\<span class="material-symbols-outlined"\>dashboard\</span\>  
\<span class=""\>Dashboard\</span\>  
\</a\>  
\<a class="flex items-center gap-3 p-3 transition-all text-ink-primary hover:bg-secondary-container hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_47}}"\>  
\<span class="material-symbols-outlined"\>description\</span\>  
\<span class=""\>Papers\</span\>  
\</a\>  
\<a class="flex items-center gap-3 p-3 transition-all text-ink-primary hover:bg-secondary-container hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_39}}"\>  
\<span class="material-symbols-outlined"\>search\</span\>  
\<span class=""\>Search\</span\>  
\</a\>  
\<a class="flex items-center gap-3 p-3 transition-all text-ink-primary hover:bg-secondary-container hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_48}}"\>  
\<span class="material-symbols-outlined"\>chat\_bubble\</span\>  
\<span class=""\>Ask a Paper\</span\>  
\</a\>  
\<a class="flex items-center gap-3 p-3 border-border-thin border-black translate-x-shadow-sm translate-y-shadow-sm shadow-none text-ink-primary" href="{{DATA:SCREEN:SCREEN\_59}}"\>  
\<span class="material-symbols-outlined"\>account\_tree\</span\>  
\<span class=""\>Pipeline\</span\>  
\</a\>  
\<a class="flex items-center gap-3 p-3 transition-all text-ink-primary hover:bg-secondary-container hover:translate-x-shadow-sm hover:translate-y-shadow-sm hover:shadow-none" href="{{DATA:SCREEN:SCREEN\_45}}"\>  
\<span class="material-symbols-outlined"\>query\_stats\</span\>  
\<span class=""\>Queries\</span\>  
\</a\>  
\</nav\>  
\<a class="mt-auto block" href="{{DATA:SCREEN:SCREEN\_15}}"\>  
\<button class="w-full p-4 bg-primary text-on-primary border-4 border-black shadow-solid-md font-black uppercase text-sm neo-button"\>New Analysis\</button\>  
\</a\>  
\</aside\>  
\<\!-- Main Content Canvas \--\>  
\<main class="flex-1 flex flex-col overflow-hidden"\>  
\<\!-- TopAppBar \--\>  
\<header class="flex items-center justify-between px-gutter py-4 w-full sticky top-0 z-10 bg-surface dark:bg-surface-main border-b-border-thick border-border-heavy border-b-4 border-black shadow-solid shadow-md"\>  
\<div class="flex items-center gap-4"\>  
\<span class="font-headline-md text-headline-md font-black text-ink-primary dark:text-ink-inverse"\>Upload Paper\</span\>  
\</div\>  
\<div class="flex items-center gap-6"\>  
\<div class="relative hidden md:block"\>  
\<input class="pl-10 pr-4 py-2 border-4 border-black bg-white w-64 font-bold text-sm" placeholder="Search archive..." type="text"\>  
\<span class="material-symbols-outlined absolute left-3 top-1/2 \-translate-y-1/2"\>search\</span\>  
\</div\>  
\<div class="flex gap-4"\>  
\<button class="p-2 border-4 border-black bg-white hover:bg-secondary-container transition-transform duration-75"\>  
\<span class="material-symbols-outlined"\>notifications\</span\>  
\</button\>  
\<button class="p-2 border-4 border-black bg-white hover:bg-secondary-container transition-transform duration-75"\>  
\<span class="material-symbols-outlined"\>settings\</span\>  
\</button\>  
\<div class="w-12 h-12 border-4 border-black bg-primary"\>  
\<img class="w-full h-full object-cover" data-alt="A high-contrast, black and white profile avatar in a punk-rock neo-brutalist style. The figure is a stylized silhouette against a stark white background, looking authoritative and modern, reflecting the research and technology focus of the app." src="https://lh3.googleusercontent.com/aida-public/AB6AXuDB0BZAiHPm9a0e6iFLInjGoLfqnrY8rHvL-zF057TFV1s4ZbAlG27AzlUntnF\_zk2bpJB4VMtaT6hFptl94WCpIpet07mUblajnrXWPS7Q0zlgPX5XU19dadnyqAai\_XRdR7zWmVwRpkpQZ\_FUlu46SYAp2RywnEyvawOqsOao8mkoFtxq9whL0seTkcs9YLcIFrjCUDwPXzUXdWxyz2nle5Rodper3YfzpO7DPdaYJ9B4Qu4y0VCf"\>  
\</div\>  
\</div\>  
\</div\>  
\</header\>  
\<\!-- Scrollable Content \--\>  
\<div class="flex-1 overflow-y-auto p-8 flex gap-gutter"\>  
\<\!-- Center: Upload Area & Metadata \--\>  
\<div class="flex-\[2\] flex flex-col gap-gutter"\>  
\<\!-- Drop Zone \--\>  
\<div class="dashed-border bg-white p-12 flex flex-col items-center justify-center gap-6 min-h-\[350px\] cursor-pointer hover:bg-surface-container transition-colors group"\>  
\<div class="w-24 h-24 border-4 border-black bg-primary flex items-center justify-center shadow-solid-md group-hover:translate-x-1 group-hover:translate-y-1 group-hover:shadow-none transition-all"\>  
\<span class="material-symbols-outlined text-on-primary text-5xl"\>cloud\_upload\</span\>  
\</div\>  
\<div class="text-center"\>  
\<h2 class="font-headline-md text-headline-md uppercase"\>Drop your paper here\</h2\>  
\<p class="font-body-lg text-secondary"\>PDF, DOCX or LaTeX up to 50MB\</p\>  
\</div\>  
\<button class="px-8 py-3 bg-white border-4 border-black shadow-solid-md font-black uppercase neo-button"\>  
                            Browse Files  
                        \</button\>  
\</div\>  
\<\!-- Metadata Form \--\>  
\<section class="bg-white border-4 border-black p-8 shadow-solid-lg"\>  
\<div class="border-b-2 border-black pb-4 mb-8"\>  
\<h3 class="font-headline-md text-2xl uppercase tracking-tighter"\>Metadata Info\</h3\>  
\</div\>  
\<form class="grid grid-cols-1 md:grid-cols-2 gap-8"\>  
\<div class="flex flex-col gap-2"\>  
\<label class="uppercase font-black text-xs tracking-widest"\>Document Title\</label\>  
\<input class="p-4 border-4 border-black font-body-md bg-white" placeholder="e.g. Attention Is All You Need" type="text"\>  
\</div\>  
\<div class="flex flex-col gap-2"\>  
\<label class="uppercase font-black text-xs tracking-widest"\>Primary Author\</label\>  
\<input class="p-4 border-4 border-black font-body-md bg-white" placeholder="e.g. Vaswani, A." type="text"\>  
\</div\>  
\<div class="flex flex-col gap-2"\>  
\<label class="uppercase font-black text-xs tracking-widest"\>Publication Date\</label\>  
\<input class="p-4 border-4 border-black font-body-md bg-white" type="date"\>  
\</div\>  
\<div class="flex flex-col gap-2"\>  
\<label class="uppercase font-black text-xs tracking-widest"\>Field of Study\</label\>  
\<select class="p-4 border-4 border-black font-body-md bg-white appearance-none"\>  
\<option\>Natural Language Processing\</option\>  
\<option\>Computer Vision\</option\>  
\<option\>Reinforcement Learning\</option\>  
\<option\>Robotics\</option\>  
\</select\>  
\</div\>  
\<div class="md:col-span-2 flex flex-col gap-2"\>  
\<label class="uppercase font-black text-xs tracking-widest"\>Initial Abstract (Optional)\</label\>  
\<textarea class="p-4 border-4 border-black font-body-md bg-white resize-none" placeholder="Paste abstract text for faster indexing..." rows="4"\>\</textarea\>  
\</div\>  
\</form\>  
\</section\>  
\<div class="flex justify-end mt-4"\>  
\<button class="px-12 py-6 bg-primary text-on-primary border-4 border-black shadow-solid-lg font-black text-xl uppercase tracking-widest neo-button"\>  
                            Start Ingestion  
                        \</button\>  
\</div\>  
\</div\>  
\<\!-- Sidebar: Processing Pipeline \--\>  
\<aside class="flex-1 flex flex-col gap-gutter"\>  
\<div class="bg-white border-4 border-black p-6 shadow-solid-lg h-full"\>  
\<h3 class="font-headline-md text-xl uppercase mb-8 border-b-2 border-black pb-2"\>Processing Pipeline\</h3\>  
\<div class="flex flex-col gap-4"\>  
\<\!-- Pipeline Item \--\>  
\<div class="border-2 border-black p-4 shadow-solid-sm bg-primary text-on-primary flex items-center justify-between"\>  
\<div class="flex items-center gap-3"\>  
\<span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;"\>check\_circle\</span\>  
\<span class="uppercase text-xs font-black"\>Validating PDF\</span\>  
\</div\>  
\<span class="text-\[10px\] font-black"\>DONE\</span\>  
\</div\>  
\<div class="border-2 border-black p-4 shadow-solid-sm bg-white flex items-center justify-between relative overflow-hidden"\>  
\<div class="flex items-center gap-3 z-10"\>  
\<span class="material-symbols-outlined animate-spin"\>refresh\</span\>  
\<span class="uppercase text-xs font-black"\>Extracting Text\</span\>  
\</div\>  
\<span class="text-\[10px\] font-black z-10"\>75%\</span\>  
\<\!-- Progress bar fill \--\>  
\<div class="absolute inset-0 bg-secondary-container w-\[75%\] h-full \-z-0"\>\</div\>  
\</div\>  
\<div class="border-2 border-black p-4 shadow-solid-sm bg-white flex items-center justify-between opacity-40"\>  
\<div class="flex items-center gap-3"\>  
\<span class="material-symbols-outlined"\>pending\</span\>  
\<span class="uppercase text-xs font-black"\>Analyzing Citations\</span\>  
\</div\>  
\<span class="text-\[10px\] font-black"\>WAITING\</span\>  
\</div\>  
\<div class="border-2 border-black p-4 shadow-solid-sm bg-white flex items-center justify-between opacity-40"\>  
\<div class="flex items-center gap-3"\>  
\<span class="material-symbols-outlined"\>pending\</span\>  
\<span class="uppercase text-xs font-black"\>Generating Summary\</span\>  
\</div\>  
\<span class="text-\[10px\] font-black"\>WAITING\</span\>  
\</div\>  
\<div class="border-2 border-black p-4 shadow-solid-sm bg-white flex items-center justify-between opacity-40"\>  
\<div class="flex items-center gap-3"\>  
\<span class="material-symbols-outlined"\>pending\</span\>  
\<span class="uppercase text-xs font-black"\>Indexing Embeddings\</span\>  
\</div\>  
\<span class="text-\[10px\] font-black"\>WAITING\</span\>  
\</div\>  
\</div\>  
\<div class="mt-12 p-4 border-2 border-black bg-surface-container-low"\>  
\<p class="text-xs font-bold leading-tight"\>  
\<span class="bg-primary text-on-primary px-1 mr-1"\>SYSTEM NOTE:\</span\>   
                                Pipeline is operating at peak capacity. Average ingestion time: 42s per 50 pages.   
                            \</p\>  
\</div\>  
\<div class="mt-auto pt-8"\>  
\<div class="aspect-square w-full border-4 border-black relative overflow-hidden bg-black"\>  
\<img class="w-full h-full object-cover grayscale opacity-80" data-alt="A brutalist architectural scan or abstract digital blueprint showing interconnected data nodes and pathways. The image is strictly monochromatic, high contrast, featuring sharp black geometric lines on a stark white background, creating a feeling of technical precision and complex AI processing structures." src="https://lh3.googleusercontent.com/aida-public/AB6AXuBaC4X7qa9gaknEYcY0EtGB7v-\_Emj3M9\_BtVnWOZpDersDDwu6bkY\_DoIeZATatnHgC0Xg58MfX64Qbf0lsyXfPv7SYfX0hOwIPJvd4Uoth2hhoNef5\_xYmgq3JN6lEctXapQRkPslJRVWfk1muBU5-EyhwaOsGY6-2Z\_21WBxABfFxUzJtyhUUaGGqYiMw7not7fjns3JFxKbOlrQaj-nuwO1sEdZ40UmMFWn6J658G-ul3RfrIZz"\>  
\<div class="absolute inset-0 bg-gradient-to-t from-black to-transparent opacity-60"\>\</div\>  
\<div class="absolute bottom-4 left-4 text-white uppercase font-black text-xs"\>Live System Visualization\</div\>  
\</div\>  
\</div\>  
\</div\>  
\</aside\>  
\</div\>  
\</main\>  
\</div\>  
\<\!-- Micro-interaction for feedback \--\>  
\<script\>  
        const dropzone \= document.querySelector('.dashed-border');  
        dropzone.addEventListener('mouseenter', () \=\> {  
            dropzone.style.backgroundImage \= "url(\\"data:image/svg+xml,%3csvg width='100%25' height='100%25' xmlns='http://www.w3.org/2000/svg'%3e%3crect width='100%25' height='100%25' fill='none' stroke='black' stroke-width='12' stroke-dasharray='20%2c 10' stroke-dashoffset='0' stroke-linecap='square'/%3e%3c/svg%3e\\")";  
        });  
        dropzone.addEventListener('mouseleave', () \=\> {  
            dropzone.style.backgroundImage \= "url(\\"data:image/svg+xml,%3csvg width='100%25' height='100%25' xmlns='http://www.w3.org/2000/svg'%3e%3crect width='100%25' height='100%25' fill='none' stroke='black' stroke-width='8' stroke-dasharray='16%2c 16' stroke-dashoffset='0' stroke-linecap='square'/%3e%3c/svg%3e\\")";  
        });  
          
        // Simple form "lift" effect  
        const inputs \= document.querySelectorAll('input, select, textarea');  
        inputs.forEach(input \=\> {  
            input.addEventListener('focus', () \=\> {  
                input.parentElement.classList.add('translate-x-\[-2px\]', 'translate-y-\[-2px\]');  
            });  
            input.addEventListener('blur', () \=\> {  
                input.parentElement.classList.remove('translate-x-\[-2px\]', 'translate-y-\[-2px\]');  
            });  
        });  
    \</script\>

\</body\>\</html\>

\<\!-- Landing Page | Retro Style \[Interactive\] \- Verified \--\>  
\<\!DOCTYPE html\>\<html class="light" lang="en" style=""\>\<head\>  
\<meta charset="utf-8"\>  
\<meta content="width=device-width, initial-scale=1.0" name="viewport"\>  
\<title\>ResearchRadar | AI/ML Research Tracker\</title\>  
\<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"\>\</script\>  
\<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700;800;900\&amp;family=Plus+Jakarta+Sans:wght@400;500;600;700;800\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1\&amp;display=swap" rel="stylesheet"\>  
\<script id="tailwind-config"\>  
        tailwind.config \= {  
            darkMode: "class",  
            theme: {  
                extend: {  
                    "colors": {  
                        "on-primary-container": "\#848484",  
                        "primary-fixed": "\#e2e2e2",  
                        "on-primary-fixed": "\#1b1b1b",  
                        "on-error-container": "\#93000a",  
                        "on-secondary": "\#ffffff",  
                        "secondary-fixed": "\#e2e2e2",  
                        "on-secondary-fixed-variant": "\#454747",  
                        "error": "\#ba1a1a",  
                        "error-container": "\#ffdad6",  
                        "surface-container-lowest": "\#ffffff",  
                        "surface-main": "\#FFFFFF",  
                        "surface-tint": "\#5e5e5e",  
                        "on-primary": "\#ffffff",  
                        "primary": "\#000000",  
                        "inverse-surface": "\#303030",  
                        "on-primary-fixed-variant": "\#474747",  
                        "on-secondary-fixed": "\#1a1c1c",  
                        "ink-primary": "\#000000",  
                        "outline-variant": "\#cfc4c5",  
                        "shadow-solid": "\#000000",  
                        "outline": "\#7e7576",  
                        "background": "\#f9f9f9",  
                        "secondary": "\#5d5f5f",  
                        "secondary-container": "\#dfe0e0",  
                        "on-surface": "\#1b1b1b",  
                        "surface-bright": "\#f9f9f9",  
                        "tertiary-fixed-dim": "\#c6c6c6",  
                        "on-background": "\#1b1b1b",  
                        "on-tertiary-fixed-variant": "\#474747",  
                        "on-surface-variant": "\#4c4546",  
                        "on-error": "\#ffffff",  
                        "secondary-fixed-dim": "\#c6c6c7",  
                        "surface": "\#f9f9f9",  
                        "surface-dim": "\#dadada",  
                        "inverse-on-surface": "\#f1f1f1",  
                        "tertiary-fixed": "\#e2e2e2",  
                        "surface-container-highest": "\#e2e2e2",  
                        "on-secondary-container": "\#616363",  
                        "surface-container-high": "\#e8e8e8",  
                        "primary-fixed-dim": "\#c6c6c6",  
                        "surface-container": "\#eeeeee",  
                        "tertiary-container": "\#1b1b1b",  
                        "ink-inverse": "\#FFFFFF",  
                        "on-tertiary-fixed": "\#1b1b1b",  
                        "surface-container-low": "\#f3f3f3",  
                        "primary-container": "\#1b1b1b",  
                        "on-tertiary-container": "\#848484",  
                        "inverse-primary": "\#c6c6c6",  
                        "border-heavy": "\#000000",  
                        "surface-variant": "\#e2e2e2",  
                        "tertiary": "\#000000",  
                        "on-tertiary": "\#ffffff"  
                    },  
                    "borderRadius": {  
                        "DEFAULT": "0px",  
                        "lg": "0px",  
                        "xl": "0px",  
                        "full": "9999px"  
                    },  
                    "spacing": {  
                        "unit": "4px",  
                        "shadow-md": "4px",  
                        "border-thin": "2px",  
                        "gutter": "24px",  
                        "border-thick": "4px",  
                        "margin-page": "32px",  
                        "shadow-lg": "8px",  
                        "shadow-sm": "2px"  
                    },  
                    "fontFamily": {  
                        "display-hero": \["Space Grotesk"\],  
                        "headline-lg": \["Space Grotesk"\],  
                        "headline-lg-mobile": \["Space Grotesk"\],  
                        "body-md": \["Plus Jakarta Sans"\],  
                        "label-sm": \["Plus Jakarta Sans"\],  
                        "headline-md": \["Space Grotesk"\],  
                        "body-lg": \["Plus Jakarta Sans"\]  
                    },  
                    "fontSize": {  
                        "display-hero": \["120px", {"lineHeight": "0.8", "letterSpacing": "-0.05em", "fontWeight": "900"}\],  
                        "headline-lg": \["72px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                        "headline-lg-mobile": \["48px", {"lineHeight": "1.0", "letterSpacing": "-0.02em", "fontWeight": "900"}\],  
                        "body-md": \["16px", {"lineHeight": "1.5", "fontWeight": "700"}\],  
                        "label-sm": \["12px", {"lineHeight": "1.0", "letterSpacing": "0.1em", "fontWeight": "900"}\],  
                        "headline-md": \["32px", {"lineHeight": "1.1", "letterSpacing": "-0.01em", "fontWeight": "900"}\],  
                        "body-lg": \["18px", {"lineHeight": "1.5", "fontWeight": "700"}\]  
                    }  
                },  
            },  
        }  
    \</script\>  
\<style\>  
        body {  
            background-color: \#f9f9f9;  
            background-image:   
                linear-gradient(45deg, \#e2e2e2 12.5%, transparent 12.5%, transparent 50%, \#e2e2e2 50%, \#e2e2e2 62.5%, transparent 62.5%, transparent 100%);  
            background-size: 8px 8px;  
            cursor: crosshair;  
        }

        .material-symbols-outlined {  
            font-variation-settings: 'FILL' 0, 'wght' 700, 'GRAD' 0, 'opsz' 48;  
        }

        .neo-shadow-lg {  
            box-shadow: 8px 8px 0px 0px \#000000;  
        }

        .neo-shadow-md {  
            box-shadow: 4px 4px 0px 0px \#000000;  
        }

        .neo-shadow-sm {  
            box-shadow: 2px 2px 0px 0px \#000000;  
        }

        .btn-press:active {  
            transform: translate(4px, 4px);  
            box-shadow: 0px 0px 0px 0px \#000000;  
        }

        .btn-press-sm:active {  
            transform: translate(2px, 2px);  
            box-shadow: 0px 0px 0px 0px \#000000;  
        }

        .bento-grid {  
            display: grid;  
            grid-template-columns: repeat(12, 1fr);  
            gap: 24px;  
        }

        @media (max-width: 768px) {  
            .bento-grid {  
                grid-template-columns: repeat(4, 1fr);  
            }  
        }  
    \</style\>  
\</head\>  
\<body class="font-body-md text-ink-primary overflow-x-hidden"\>  
\<\!-- Top Navigation Anchor (Shared Component: TopAppBar) \--\>  
\<header class="bg-surface border-b-border-thick border-border-heavy flex items-center justify-between px-gutter py-4 w-full sticky top-0 z-50 neo-shadow-md"\>  
\<div class="flex items-center gap-4"\>  
\<a class="" href="{{DATA:SCREEN:SCREEN\_24}}"\>\<h1 class="font-headline-md text-headline-md font-black text-ink-primary"\>ResearchRadar\</h1\>\</a\>  
\<span class="bg-primary text-on-primary px-3 py-1 font-label-sm text-label-sm border-border-thin border-black"\>ALPHA V.01\</span\>  
\</div\>  
\<div class="hidden md:flex items-center gap-8"\>  
\<nav class="flex gap-6"\>\<a class="text-secondary font-body-md hover:text-ink-primary transition-colors" href="{{DATA:SCREEN:SCREEN\_55}}"\>Dashboard\</a\>\<a class="text-secondary font-body-md hover:text-ink-primary transition-colors" href="{{DATA:SCREEN:SCREEN\_47}}"\>Papers\</a\>\<a class="text-secondary font-body-md hover:text-ink-primary transition-colors" href="{{DATA:SCREEN:SCREEN\_39}}"\>Search\</a\>\<a class="text-secondary font-body-md hover:text-ink-primary transition-colors" href="{{DATA:SCREEN:SCREEN\_59}}"\>Pipeline\</a\>\<a class="text-secondary font-body-md hover:text-ink-primary transition-colors" href="{{DATA:SCREEN:SCREEN\_48}}"\>Ask AI\</a\>\<a class="text-secondary font-body-md hover:text-ink-primary transition-colors" href="{{DATA:SCREEN:SCREEN\_45}}"\>Queries\</a\>\</nav\>  
\<div class="flex items-center gap-4"\>  
\<button class="material-symbols-outlined p-2 hover:bg-secondary-container transition-all"\>notifications\</button\>  
\<button class="material-symbols-outlined p-2 hover:bg-secondary-container transition-all"\>settings\</button\>  
\<div class="w-10 h-10 border-border-thin border-black bg-white flex items-center justify-center neo-shadow-sm"\>  
\<span class="material-symbols-outlined"\>account\_circle\</span\>  
\</div\>  
\</div\>  
\</div\>  
\<\!-- Mobile Menu Trigger \--\>  
\<button class="md:hidden material-symbols-outlined"\>menu\</button\>  
\</header\>  
\<main class="max-w-\[1400px\] mx-auto px-margin-page py-16"\>  
\<\!-- Hero Section \--\>  
\<section class="mb-24 flex flex-col items-start gap-8"\>  
\<div class="border-border-thick border-black bg-white p-8 neo-shadow-lg w-full md:w-3/4"\>  
\<p class="font-label-sm text-label-sm uppercase mb-4 tracking-widest text-secondary"\>\[ SYSTEM\_LOG: BOOT\_SEQUENCE\_COMPLETE \]\</p\>  
\<h2 class="font-display-hero text-display-hero md:text-display-hero text-\[64px\] mb-8 leading-\[0.9\]"\>ResearchRadar\</h2\>  
\<p class="font-headline-md text-headline-md max-w-2xl mb-12 border-l-border-thick border-black pl-6"\>  
                    Sovereign intelligence for AI/ML research. Track, summarize, and query the bleeding edge of innovation with neo-brutalist precision.  
                \</p\>  
\<a class="block w-fit" href="{{DATA:SCREEN:SCREEN\_15}}"\>\<button class="bg-primary text-on-primary px-12 py-6 font-headline-md text-headline-md border-border-thick border-black neo-shadow-md btn-press transition-all flex items-center gap-4"\>Launch Dashboard \<span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;"\>arrow\_forward\</span\>\</button\>\</a\>  
\</div\>  
\</section\>  
\<\!-- Bento Features Grid \--\>  
\<div class="bento-grid"\>  
\<\!-- Scheduled Pipeline Card \--\>  
\<div class="col-span-12 md:col-span-8 bg-white border-border-thick border-black p-8 neo-shadow-lg flex flex-col justify-between group hover:-translate-y-1 transition-transform"\>  
\<div\>  
\<div class="flex justify-between items-start mb-12"\>  
\<span class="material-symbols-outlined text-4xl" style="font-variation-settings: 'FILL' 1;"\>account\_tree\</span\>  
\<span class="font-label-sm text-label-sm border-border-thin border-black px-4 py-2 bg-secondary-container"\>01 / PIPELINE\</span\>  
\</div\>  
\<h3 class="font-headline-md text-headline-md mb-4 uppercase"\>Scheduled Pipeline\</h3\>  
\<p class="font-body-lg text-body-lg text-secondary mb-8"\>Automated ingestion of ArXiv, OpenReview, and GitHub. Set your keywords, define your filters, and let the radar scan the horizon 24/7.\</p\>  
\</div\>  
\<div class="border-t-border-thin border-black pt-6 flex gap-4 overflow-hidden"\>  
\<div class="px-4 py-2 bg-white border-border-thin border-black neo-shadow-sm font-label-sm"\>TRANSFORMERS\</div\>  
\<div class="px-4 py-2 bg-white border-border-thin border-black neo-shadow-sm font-label-sm"\>DIFFUSION\</div\>  
\<div class="px-4 py-2 bg-white border-border-thin border-black neo-shadow-sm font-label-sm"\>LLM\_ARCH\</div\>  
\<div class="px-4 py-2 bg-white border-border-thin border-black neo-shadow-sm font-label-sm opacity-50"\>STABLE\_DIFFUSION\</div\>  
\</div\>  
\</div\>  
\<\!-- Visual Context Image (Dithered Aesthetic) \--\>  
\<div class="col-span-12 md:col-span-4 h-\[400px\] border-border-thick border-black neo-shadow-lg relative overflow-hidden bg-black"\>  
\<img class="w-full h-full object-cover mix-blend-screen opacity-80" data-alt="A gritty, high-contrast black and white digital artwork showing complex neural network nodes connected by thick, brutalist lines. The style is inspired by 1980s computer terminal graphics with a heavy dithered texture and stark white geometric shapes against a deep black background. The mood is technical, objective, and authoritative, perfectly matching the neo-brutalist retro aesthetic." src="https://lh3.googleusercontent.com/aida-public/AB6AXuA1S-CttcHOkoTWwcKZrqcJVQDIU2OAg7DP3D\_V6KW7zt7lv0oMyoXr870cZj6OifsaXiEKHnX4Ty8n1hK3wKohbtHhYqknmZb8IjcBBvwaWbUl-zYjopXib8SdtxuD2dfpwl\_EXOBRB685Y1raJcM10CWu0Vk-GavLWywRT8bucyFKYxz4732s\_QcLyvLGD7toT0IlGvsAVk6aJvKQaiMK1n2evwBs9ccqVPfeqOtvl5UTZw4KacZw"\>  
\<div class="absolute inset-0 flex items-center justify-center p-8 bg-black/40"\>  
\<div class="text-white border-border-thick border-white p-4 font-label-sm bg-black/60 backdrop-blur-sm"\>  
                        \[ REAL\_TIME\_LATENT\_SPACE\_VISUALIZATION \]  
                    \</div\>  
\</div\>  
\</div\>  
\<\!-- Structured Summaries \--\>  
\<div class="col-span-12 md:col-span-4 bg-white border-border-thick border-black p-8 neo-shadow-lg flex flex-col gap-6"\>  
\<div class="flex items-center gap-4 border-b-border-thick border-black pb-4"\>  
\<span class="material-symbols-outlined text-3xl"\>description\</span\>  
\<h3 class="font-headline-md text-\[24px\] uppercase leading-none"\>Structured Summaries\</h3\>  
\</div\>  
\<p class="font-body-md text-body-md text-secondary"\>No more fluff. Get methodology, results, and limitations in a standardized terminal-ready format.\</p\>  
\<div class="mt-auto bg-surface border-border-thin border-black p-4 font-mono text-\[12px\] space-y-1"\>  
\<div class="text-ink-primary"\>\&gt; PARSING\_METRICS...\</div\>  
\<div class="text-ink-primary"\>\&gt; SOTA\_COMPARISON: POSITIVE\</div\>  
\<div class="text-ink-primary"\>\&gt; COMPUTE\_EFFICIENCY: HIGH\</div\>  
\</div\>  
\</div\>  
\<\!-- Grounded AI Chat \--\>  
\<div class="col-span-12 md:col-span-4 bg-white border-border-thick border-black p-8 neo-shadow-lg flex flex-col gap-6"\>  
\<div class="flex items-center gap-4 border-b-border-thick border-black pb-4"\>  
\<span class="material-symbols-outlined text-3xl"\>chat\_bubble\</span\>  
\<h3 class="font-headline-md text-\[24px\] uppercase leading-none"\>Grounded AI Chat\</h3\>  
\</div\>  
\<p class="font-body-md text-body-md text-secondary"\>Interrogate your library. Answers are directly linked to specific paper coordinates, ensuring 0% hallucination.\</p\>  
\<div class="mt-auto space-y-3"\>  
\<div class="bg-black text-white p-3 font-body-md text-sm ml-4 border-border-thin border-black"\>Explain Eq. 4?\</div\>  
\<div class="bg-secondary-container p-3 font-body-md text-sm mr-4 border-border-thin border-black neo-shadow-sm"\>Equation 4 defines the Attention mechanism... \[Ref: Vaswani et al.\]\</div\>  
\</div\>  
\</div\>  
\<\!-- Revision Tracking \--\>  
\<div class="col-span-12 md:col-span-4 bg-white border-border-thick border-black p-8 neo-shadow-lg flex flex-col gap-6"\>  
\<div class="flex items-center gap-4 border-b-border-thick border-black pb-4"\>  
\<span class="material-symbols-outlined text-3xl"\>history\_edu\</span\>  
\<h3 class="font-headline-md text-\[24px\] uppercase leading-none"\>Revision Tracking\</h3\>  
\</div\>  
\<p class="font-body-md text-body-md text-secondary"\>Monitor paper updates, errata, and version deltas. Stay ahead of the peer-review cycle with delta alerts.\</p\>  
\<div class="mt-auto bg-error-container border-border-thin border-black p-4 flex items-center justify-between"\>  
\<span class="font-label-sm text-error"\>CRITICAL\_UPDATE: v2.01\</span\>  
\<span class="material-symbols-outlined text-error"\>priority\_high\</span\>  
\</div\>  
\</div\>  
\<\!-- Full Width Stats/Status Bar \--\>  
\<div class="col-span-12 bg-primary text-on-primary border-border-thick border-black p-6 flex flex-wrap justify-between items-center neo-shadow-lg"\>  
\<div class="flex items-center gap-8"\>  
\<div class="flex flex-col"\>  
\<span class="font-label-sm text-on-primary-container"\>PAPERS\_INDEXED\</span\>  
\<span class="font-headline-md text-\[32px\]"\>1,248,390\</span\>  
\</div\>  
\<div class="w-\[2px\] h-12 bg-on-primary-container"\>\</div\>  
\<div class="flex flex-col"\>  
\<span class="font-label-sm text-on-primary-container"\>NODES\_MAPPED\</span\>  
\<span class="font-headline-md text-\[32px\]"\>4.2M\</span\>  
\</div\>  
\<div class="w-\[2px\] h-12 bg-on-primary-container"\>\</div\>  
\<div class="flex flex-col"\>  
\<span class="font-label-sm text-on-primary-container"\>LATENCY\</span\>  
\<span class="font-headline-md text-\[32px\]"\>14MS\</span\>  
\</div\>  
\</div\>  
\<div class="flex items-center gap-4"\>  
\<div class="w-4 h-4 bg-error animate-pulse"\>\</div\>  
\<span class="font-label-sm tracking-widest"\>SYSTEM\_LIVE\_STATUS\_OK\</span\>  
\</div\>  
\</div\>  
\</div\>  
\<\!-- Section 2: Methodology \--\>  
\<section class="mt-32"\>  
\<div class="flex flex-col md:flex-row gap-16 items-start"\>  
\<div class="flex-1"\>  
\<h2 class="font-headline-lg text-headline-lg uppercase mb-12"\>The Machine \<br\>Methodology\</h2\>  
\<div class="space-y-8"\>  
\<div class="border-l-border-thick border-black pl-8 py-2"\>  
\<h4 class="font-headline-md text-\[24px\] mb-2 uppercase"\>01 / Vector Sovereignty\</h4\>  
\<p class="font-body-md text-secondary"\>We don't just store PDFs. We vector-map every semantic nuance, creating a high-dimensional atlas of human knowledge.\</p\>  
\</div\>  
\<div class="border-l-border-thick border-black pl-8 py-2"\>  
\<h4 class="font-headline-md text-\[24px\] mb-2 uppercase"\>02 / Temporal Tracking\</h4\>  
\<p class="font-body-md text-secondary"\>Research is a river. We track the flow, identifying when paradigms shift and when hype cycles peak.\</p\>  
\</div\>  
\<div class="border-l-border-thick border-black pl-8 py-2"\>  
\<h4 class="font-headline-md text-\[24px\] mb-2 uppercase"\>03 / Objective Filtering\</h4\>  
\<p class="font-body-md text-secondary"\>Our AI doesn't have opinions. It extracts facts, metrics, and verifiable claims with cold, hard logic.\</p\>  
\</div\>  
\</div\>  
\</div\>  
\<div class="flex-1 w-full bg-white border-border-thick border-black p-8 neo-shadow-lg relative overflow-hidden"\>  
\<div class="absolute top-4 right-4 text-secondary font-label-sm"\>\[ DIAGRAM\_V.44 \]\</div\>  
\<div class="flex flex-col gap-4"\>  
\<div class="h-4 w-3/4 bg-primary"\>\</div\>  
\<div class="h-4 w-1/2 bg-secondary"\>\</div\>  
\<div class="h-4 w-full bg-secondary-container"\>\</div\>  
\<div class="grid grid-cols-4 gap-4 mt-8"\>  
\<div class="aspect-square bg-black border-border-thin border-black"\>\</div\>  
\<div class="aspect-square bg-white border-border-thin border-black neo-shadow-sm"\>\</div\>  
\<div class="aspect-square bg-black border-border-thin border-black"\>\</div\>  
\<div class="aspect-square bg-secondary border-border-thin border-black"\>\</div\>  
\</div\>  
\<div class="mt-8 p-6 border-border-thick border-black bg-surface"\>  
\<p class="font-body-md italic"\>"In the noise of information, structure is the only signal that matters."\</p\>  
\</div\>  
\</div\>  
\</div\>  
\</div\>  
\</section\>  
\<\!-- CTA Section \--\>  
\<section class="mt-32 text-center py-24 border-border-thick border-black bg-white neo-shadow-lg relative overflow-hidden"\>  
\<div class="absolute top-0 left-0 w-full h-2 bg-primary"\>\</div\>  
\<h2 class="font-headline-lg text-headline-lg uppercase mb-8"\>Stop Reading.\<br\>Start Knowing.\</h2\>  
\<p class="font-headline-md text-headline-md max-w-2xl mx-auto mb-12"\>  
                Join the researchers using Radar to dominate their fields.  
            \</p\>  
\<div class="flex flex-col md:flex-row gap-6 justify-center items-center"\>  
\<button class="bg-primary text-on-primary px-16 py-6 font-headline-md text-headline-md border-border-thick border-black neo-shadow-md btn-press uppercase"\>Access Beta\</button\>  
\<button class="bg-white text-ink-primary px-16 py-6 font-headline-md text-headline-md border-border-thick border-black neo-shadow-md btn-press-sm uppercase"\>Documentation\</button\>  
\</div\>  
\</section\>  
\</main\>  
\<\!-- Footer \--\>  
\<footer class="bg-black text-white border-t-border-thick border-black py-16 px-margin-page mt-32"\>  
\<div class="max-w-\[1400px\] mx-auto grid grid-cols-1 md:grid-cols-4 gap-12"\>  
\<div class="col-span-1 md:col-span-2"\>  
\<h2 class="font-headline-md text-headline-md mb-6 uppercase"\>ResearchRadar\</h2\>  
\<p class="text-on-primary-container max-w-sm mb-8"\>  
                    The ultimate analytical shell for modern machine learning research. Designed for those who demand structural clarity in an era of chaos.  
                \</p\>  
\<div class="flex gap-4"\>  
\<a class="w-10 h-10 border-border-thin border-white flex items-center justify-center hover:bg-white hover:text-black transition-all" href="\#"\>𝕏\</a\>  
\<a class="w-10 h-10 border-border-thin border-white flex items-center justify-center hover:bg-white hover:text-black transition-all" href="\#"\>GH\</a\>  
\<a class="w-10 h-10 border-border-thin border-white flex items-center justify-center hover:bg-white hover:text-black transition-all" href="\#"\>IN\</a\>  
\</div\>  
\</div\>  
\<div\>  
\<h4 class="font-label-sm uppercase mb-6 text-on-primary-container"\>PLATFORM\</h4\>  
\<ul class="space-y-4 font-body-md text-sm"\>  
\<li class=""\>\<a class="hover:underline" href="\#"\>Dashboard\</a\>\</li\>  
\<li class=""\>\<a class="hover:underline" href="\#"\>API Reference\</a\>\</li\>  
\<li class=""\>\<a class="hover:underline" href="\#"\>CLI Tooling\</a\>\</li\>  
\<li class=""\>\<a class="hover:underline" href="\#"\>Security\</a\>\</li\>  
\</ul\>  
\</div\>  
\<div\>  
\<h4 class="font-label-sm uppercase mb-6 text-on-primary-container"\>LEGAL\</h4\>  
\<ul class="space-y-4 font-body-md text-sm"\>  
\<li class=""\>\<a class="hover:underline" href="\#"\>Privacy Policy\</a\>\</li\>  
\<li class=""\>\<a class="hover:underline" href="\#"\>Terms of Service\</a\>\</li\>  
\<li class=""\>\<a class="hover:underline" href="\#"\>Data Governance\</a\>\</li\>  
\</ul\>  
\</div\>  
\</div\>  
\<div class="max-w-\[1400px\] mx-auto mt-16 pt-8 border-t-border-thin border-on-primary-container flex flex-col md:flex-row justify-between items-center gap-4"\>  
\<p class="font-label-sm text-on-primary-container"\>© 2024 RESEARCHRADAR.ALL RIGHTS RESERVED.\</p\>  
\<p class="font-label-sm text-on-primary-container"\>\[ 40.7128° N, 74.0060° W \]\</p\>  
\</div\>  
\</footer\>  
\<script\>  
        // Micro-interactions and subtle effects  
        document.querySelectorAll('button').forEach(button \=\> {  
            button.addEventListener('mouseenter', () \=\> {  
                // Subtle lift or sound effect could go here  
            });  
        });

        // Background diagonal scroll effect on move (optional flavor)  
        window.addEventListener('scroll', () \=\> {  
            const scrolled \= window.pageYOffset;  
            document.body.style.backgroundPosition \= \`${scrolled \* 0.1}px ${scrolled \* 0.1}px\`;  
        });  
    \</script\>

\</body\>\</html\>  
