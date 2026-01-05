// =====================================================
// PROJECT: MALIK AI (All-in-One Multimodal AI App)
// =====================================================

// -----------------------------------------------------
// CORE OBJECTIVE
// -----------------------------------------------------
APP_OBJECTIVE = {
    description: "Build a high-performance, multimodal All-in-One AI application",
    performance_goal: "Must outperform industry standards in speed and features",
    naming_rule: {
        replace_all_references: "Gemini",
        with: "Malik AI"
    }
}

// -----------------------------------------------------
// BRANDING & UI REQUIREMENTS
// -----------------------------------------------------
BRANDING = {
    identity: {
        top_banner_text: "Created by Malik Waseem",
        always_visible: true,
        primary_logo: {
            icon: "M",
            usage: "App Logo"
        }
    },

    greeting: {
        on_launch_message: "Hi, I am Malik AI. Created by Malik Waseem."
    },

    developer_info: {
        on_user_query: true,
        creator_name: "Malik Waseem",
        tiktok_id: "Malikwaseem24560"
    },

    visuals: {
        interface_size: "Normal",
        style: "Clean and Professional",
        clutter: false,
        message_bar: {
            size: "Large",
            user_friendly: true,
            buttons: ["Enter", "Send"]
        }
    },

    thinking_indicator: {
        replace_static_text: true,
        animation_type: "3-dot bouncing animation",
        label_text: "Malik is thinking..."
    }
}

// -----------------------------------------------------
// ADVANCED FEATURES (MULTIMODAL)
// -----------------------------------------------------
FEATURES = {

    search_and_knowledge: {
        integration: "Google Search Grounding",
        purpose: "Real-time, perfect, factual information",
        scope: "Any topic"
    },

    image_generation: {
        type: ["Text-to-Image", "Image-to-Image"],
        resolution: "8K",
        quality: "High-fidelity",
        watermark: false
    },

    video_synthesis: {
        engine: "Veo",

        text_to_video: {
            duration_seconds: "10-15",
            quality: "HD 8K",
            style: "Cinematic"
        },

        image_to_video: {
            input: "User-uploaded image",
            output: "Motion-rich 8K video",
            based_on: "User description"
        }
    },

    text_to_audio: {
        feature_type: "Dedicated Filter",
        output: "High-quality voice notes"
    },

    voice_and_live: {
        feature_name: "Malik AI Live",
        capabilities: [
            "Real-time voice dialogue",
            "Low latency",
            "Natural interruptions"
        ]
    },

    analysis: {
        vision_capabilities: true,
        supported_inputs: [
            "Photos",
            "Documents",
            "YouTube Videos"
        ]
    }
}

// -----------------------------------------------------
// FUNCTIONAL LOGIC & UX
// -----------------------------------------------------
UX_LOGIC = {

    speed: {
        thinking_budget: 0,
        response_type: "Instant ultra-fast responses"
    },

    downloads: {
        speed: "High-speed",
        watermark: false,
        supported_assets: ["8K Images", "HD Videos"],
        button_visibility: {
            position: "Top-right of generated asset",
            condition: "Appears only after generation"
        }
    },

    input_bar: {
        components: [
            "Text Input",
            "Microphone Button",
            "Gallery Shortcut"
        ],
        gallery_shortcut_replaces: "Standard Camera Icon",
        supported_media: [
            "Photos",
            "Videos",
            "Audio"
        ]
    },

    quick_filters: {
        position: "Above input bar",
        filters: [
            "Create Image",
            "Deep Search",
            "Image to Video",
            "Text to Audio",
            "Study Help"
        ]
    },

    audio_response_handling: {
        auto_play: true,
        playback_quality: "High fidelity",
        location: "ChatSection"
    }
}

// -----------------------------------------------------
// PRIVACY & ACCESS CONTROL
// -----------------------------------------------------
PRIVACY_ACCESS = {

    login: {
        methods: ["Gmail", "Facebook"],
        screen_text: "Login",
        extra_text: false
    },

    permissions: {
        microphone: {
            request_timing: "Only when feature is clicked",
            request_type: "Just-in-Time"
        },
        gallery: {
            request_timing: "Only when feature is clicked",
            request_type: "Just-in-Time"
        },
        no_permissions_on_login: true
    }
}

// -----------------------------------------------------
// LANGUAGE SUPPORT
// -----------------------------------------------------
LANGUAGE_SUPPORT = {
    default_language: "Normal English",
    supported_languages: "All global languages",
    special_support: [
        "Roman Urdu"
    ],
    fluency: true
}

// -----------------------------------------------------
// TECHNICAL CONSTRAINTS & STABILITY
// -----------------------------------------------------
TECHNICAL_REQUIREMENTS = {

    robustness: true,

    error_handling: {
        permission_denied: {
            handled_gracefully: true,
            user_feedback: true
        }
    },

    video_generation: {
        character_consistency: true,
        environment_consistency: true
    },

    brand_consistency: {
        enforced: true,
        brand_name: "Malik AI"
    }
}

// =====================================================
// END OF MALIK AI APPLICATION SPECIFICATION
// =====================================================
