# avatar.py
import streamlit.components.v1 as components

def animated_avatar(
    animation="idle",
    reaction_text="Waiting for your question",
    body_language="Neutral",
    gender="Female",
    age=30,
    size="large",
    condition="sah",
    emotion="Neutral"
):
    """Generate a realistic animated avatar with proper facial expressions and movements"""
    
    # Size settings
    if size == "large":
        width = 480
        height = 580
    elif size == "medium":
        width = 380
        height = 460
    else:
        width = 280
        height = 340
    
    # Check if there's active conversation
    has_conversation = animation != "idle" and emotion != "Neutral"
    
    # Emotion color mapping
    emotion_colors = {
        "neutral": {"bg": "#f8fafc", "primary": "#94a3b8"},
        "listening": {"bg": "#f0fdf4", "primary": "#22c55e"},
        "worried": {"bg": "#fef9e7", "primary": "#f39c12"},
        "anxious": {"bg": "#fef9e7", "primary": "#e67e22"},
        "confused": {"bg": "#ebf5fb", "primary": "#3498db"},
        "frustrated": {"bg": "#fdedec", "primary": "#e74c3c"},
        "pain": {"bg": "#fdedec", "primary": "#c0392b"},
        "distressed": {"bg": "#fdedec", "primary": "#e74c3c"},
        "scared": {"bg": "#f4ecf7", "primary": "#8e44ad"},
        "terrified": {"bg": "#f4ecf7", "primary": "#6c3483"},
        "unwell": {"bg": "#d5f5e3", "primary": "#27ae60"},
        "nauseous": {"bg": "#d5f5e3", "primary": "#27ae60"},
        "stressed": {"bg": "#fef9e7", "primary": "#f39c12"},
        "in pain": {"bg": "#fdedec", "primary": "#c0392b"},
        "uncomfortable": {"bg": "#fef9e7", "primary": "#f39c12"},
        "frightened": {"bg": "#f4ecf7", "primary": "#8e44ad"},
        "tired": {"bg": "#f2f4f4", "primary": "#95a5a6"},
        "light_sensitive": {"bg": "#fdedec", "primary": "#e74c3c"}
    }
    
    # Get emotion color
    emotion_lower = emotion.lower()
    if not has_conversation:
        emotion_lower = "listening"
    colors = emotion_colors.get(emotion_lower, emotion_colors["neutral"])
    
    # Animation duration based on emotion
    if not has_conversation:
        duration = "4s"
    elif emotion_lower in ["pain", "distressed", "terrified"]:
        duration = "1.5s"
    elif emotion_lower in ["anxious", "worried"]:
        duration = "3s"
    else:
        duration = "2.5s"
    
    # Build the HTML with advanced avatar
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            background: transparent;
            display: flex;
            justify-content: center;
            align-items: center;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }}
        
        .avatar-container {{
            width: {width}px;
            background: linear-gradient(135deg, #ffffff 0%, {colors['bg']} 100%);
            border-radius: 24px;
            padding: 20px;
            box-shadow: 0 12px 48px rgba(0,0,0,0.08);
            border: 1px solid rgba(0,0,0,0.04);
            position: relative;
            overflow: hidden;
            transition: all 0.5s ease;
        }}
        
        .avatar-container::before {{
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(ellipse at center, {colors['primary']}10, transparent 70%);
            animation: glowPulse {duration} ease-in-out infinite;
        }}
        
        @keyframes glowPulse {{
            0%, 100% {{ transform: scale(1); opacity: 0.3; }}
            50% {{ transform: scale(1.1); opacity: 0.6; }}
        }}
        
        .avatar-scene {{
            position: relative;
            width: 100%;
            padding-top: 100%;
            border-radius: 16px;
            overflow: hidden;
            background: radial-gradient(ellipse at center bottom, {colors['primary']}08, transparent 70%);
        }}
        
        .avatar-canvas {{
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
        }}
        
        .status-bar {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: 16px;
            padding: 0 4px;
            position: relative;
            z-index: 2;
        }}
        
        .emotion-display {{
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        
        .emotion-dot {{
            width: 10px;
            height: 10px;
            border-radius: 50%;
            background: {colors['primary']};
            animation: pulse-dot {duration} ease-in-out infinite;
        }}
        
        @keyframes pulse-dot {{
            0%, 100% {{ transform: scale(1); opacity: 1; }}
            50% {{ transform: scale(0.6); opacity: 0.4; }}
        }}
        
        .emotion-text {{
            font-size: 14px;
            font-weight: 700;
            color: #1a1a2e;
            letter-spacing: 0.3px;
            transition: all 0.3s ease;
        }}
        
        .body-language-text {{
            font-size: 12px;
            color: #6b7280;
            background: rgba(255,255,255,0.8);
            padding: 4px 14px;
            border-radius: 16px;
            border: 1px solid #e5e7eb;
            transition: all 0.3s ease;
        }}
        
        .reaction-overlay {{
            position: absolute;
            bottom: 20px;
            left: 50%;
            transform: translateX(-50%);
            background: rgba(255,255,255,0.92);
            backdrop-filter: blur(8px);
            padding: 8px 20px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: 600;
            color: {colors['primary']};
            box-shadow: 0 4px 16px rgba(0,0,0,0.06);
            border: 1px solid rgba(255,255,255,0.3);
            z-index: 5;
            white-space: nowrap;
            animation: slideUp 0.5s ease-out;
            transition: all 0.5s ease;
        }}
        
        @keyframes slideUp {{
            from {{ opacity: 0; transform: translateX(-50%) translateY(10px); }}
            to {{ opacity: 1; transform: translateX(-50%) translateY(0); }}
        }}
        
        .patient-badge {{
            position: absolute;
            top: 16px;
            left: 16px;
            background: rgba(255,255,255,0.9);
            backdrop-filter: blur(8px);
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            color: #1a1a2e;
            border: 1px solid rgba(0,0,0,0.06);
            z-index: 5;
            box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        }}
        
        .condition-badge {{
            position: absolute;
            top: 16px;
            right: 16px;
            background: {colors['primary']};
            color: white;
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 600;
            z-index: 5;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
            transition: all 0.3s ease;
        }}
        
        .idle-indicator {{
            position: absolute;
            bottom: 70px;
            left: 50%;
            transform: translateX(-50%);
            background: rgba(34, 197, 94, 0.9);
            color: white;
            padding: 4px 16px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 600;
            z-index: 5;
            animation: pulse-idle 2s ease-in-out infinite;
            opacity: {1 if not has_conversation else 0};
            transition: opacity 0.5s ease;
            pointer-events: none;
        }}
        
        @keyframes pulse-idle {{
            0%, 100% {{ opacity: 0.8; transform: translateX(-50%) scale(1); }}
            50% {{ opacity: 1; transform: translateX(-50%) scale(1.05); }}
        }}
    </style>
    </head>
    <body>
        <div class="avatar-container">
            <div class="avatar-scene">
                <div class="patient-badge">{gender} · {age} yrs</div>
                <div class="condition-badge">{condition.upper()}</div>
                <div class="idle-indicator">● Listening</div>
                
                <canvas class="avatar-canvas" id="avatarCanvas" width="600" height="600"></canvas>
                
                <div class="reaction-overlay">{reaction_text}</div>
            </div>
            
            <div class="status-bar">
                <div class="emotion-display">
                    <span class="emotion-dot"></span>
                    <span class="emotion-text">{emotion if has_conversation else "Listening"}</span>
                </div>
                <span class="body-language-text">{body_language if has_conversation else "Waiting"}</span>
            </div>
        </div>
        
        <script>
            const canvas = document.getElementById('avatarCanvas');
            const ctx = canvas.getContext('2d');
            
            let time = 0;
            let blinkTimer = 0;
            let isBlinking = false;
            let eyeDirection = 0;
            let breathPhase = 0;
            
            const state = {{
                emotion: '{emotion_lower}',
                animation: '{animation}',
                gender: '{gender}',
                duration: {duration.replace('s', '')},
                hasConversation: {str(has_conversation).lower()}
            }};
            
            function drawAvatar() {{
                const w = canvas.width;
                const h = canvas.height;
                const cx = w / 2;
                const cy = h / 2;
                
                ctx.clearRect(0, 0, w, h);
                
                const grad = ctx.createRadialGradient(cx, cy - 100, 50, cx, cy, 400);
                grad.addColorStop(0, '{colors['bg']}');
                grad.addColorStop(1, '#ffffff');
                ctx.fillStyle = grad;
                ctx.fillRect(0, 0, w, h);
                
                breathPhase += 0.02;
                const breathScale = 1 + Math.sin(breathPhase) * 0.003;
                const breathOffset = Math.sin(breathPhase) * 2;
                
                ctx.save();
                ctx.translate(cx, cy);
                ctx.scale(breathScale, breathScale);
                ctx.translate(-cx, -cy);
                
                ctx.save();
                ctx.shadowColor = 'rgba(0,0,0,0.05)';
                ctx.shadowBlur = 20;
                ctx.shadowOffsetY = 5;
                
                const shoulderY = cy + 170 + breathOffset * 0.3;
                ctx.beginPath();
                ctx.ellipse(cx, shoulderY, 180, 90, 0, 0, Math.PI * 2);
                ctx.fillStyle = '#2c3e50';
                ctx.globalAlpha = 0.12;
                ctx.fill();
                ctx.globalAlpha = 1;
                ctx.shadowBlur = 0;
                
                ctx.beginPath();
                ctx.ellipse(cx, shoulderY + 20, 140, 60, 0, 0, Math.PI * 2);
                ctx.fillStyle = '#34495e';
                ctx.globalAlpha = 0.08;
                ctx.fill();
                ctx.globalAlpha = 1;
                ctx.restore();
                
                ctx.save();
                ctx.shadowColor = 'rgba(0,0,0,0.03)';
                ctx.shadowBlur = 10;
                
                const neckX = cx;
                const neckY = cy + 60 + breathOffset * 0.2;
                const neckWidth = 40;
                const neckHeight = 60;
                
                ctx.beginPath();
                ctx.ellipse(neckX, neckY + neckHeight/2, neckWidth/2, neckHeight/2, 0, 0, Math.PI * 2);
                
                const skinGrad = ctx.createLinearGradient(neckX - neckWidth/2, neckY, neckX + neckWidth/2, neckY);
                skinGrad.addColorStop(0, '#f5d0b8');
                skinGrad.addColorStop(1, '#e8c0a8');
                ctx.fillStyle = skinGrad;
                ctx.fill();
                ctx.restore();
                
                ctx.save();
                ctx.shadowColor = 'rgba(0,0,0,0.06)';
                ctx.shadowBlur = 15;
                ctx.shadowOffsetY = 3;
                
                let headRotate = 0;
                if (state.hasConversation) {{
                    if (state.animation === 'confused') {{
                        headRotate = Math.sin(time * 0.8) * 0.03;
                    }} else if (state.animation === 'pain') {{
                        headRotate = Math.sin(time * 1.2) * 0.02;
                    }} else if (state.animation === 'light_sensitive') {{
                        headRotate = -0.04 + Math.sin(time * 0.5) * 0.02;
                    }} else if (state.animation === 'neck_stiff') {{
                        headRotate = -0.05 + Math.sin(time * 0.3) * 0.01;
                    }}
                }}
                
                ctx.translate(cx, cy + 20 + breathOffset * 0.2);
                ctx.rotate(headRotate);
                
                const headRadius = 100;
                const headY = -20;
                
                ctx.beginPath();
                ctx.ellipse(0, headY, headRadius, headRadius * 1.1, 0, 0, Math.PI * 2);
                const headGrad = ctx.createRadialGradient(-20, headY - 30, 20, 0, headY, headRadius);
                headGrad.addColorStop(0, '#f5d0b8');
                headGrad.addColorStop(1, '#e8c0a8');
                ctx.fillStyle = headGrad;
                ctx.fill();
                ctx.shadowBlur = 0;
                
                ctx.save();
                const hairColor = state.gender === 'female' ? '#4a3728' : '#2c1810';
                const hairHighlight = state.gender === 'female' ? '#6b4c3b' : '#4a2c1a';
                
                ctx.beginPath();
                ctx.ellipse(0, headY - 40, 105, 65, 0, 0, Math.PI * 2);
                ctx.fillStyle = hairColor;
                ctx.fill();
                
                ctx.beginPath();
                ctx.ellipse(-20, headY - 50, 60, 40, -0.2, 0, Math.PI * 2);
                ctx.fillStyle = hairHighlight;
                ctx.globalAlpha = 0.3;
                ctx.fill();
                ctx.globalAlpha = 1;
                
                ctx.beginPath();
                ctx.ellipse(-100, headY - 10, 30, 60, -0.3, 0, Math.PI * 2);
                ctx.fillStyle = hairColor;
                ctx.fill();
                
                ctx.beginPath();
                ctx.ellipse(100, headY - 10, 30, 60, 0.3, 0, Math.PI * 2);
                ctx.fillStyle = hairColor;
                ctx.fill();
                ctx.restore();
                
                ctx.save();
                const browY = headY - 30;
                const browWidth = 35;
                const browHeight = 10;
                
                let browOffset = 0;
                let browTension = 0;
                
                if (state.hasConversation) {{
                    if (state.emotion.includes('worried') || state.emotion.includes('anxious')) {{
                        browOffset = -3;
                        browTension = 0.3;
                    }} else if (state.emotion.includes('pain') || state.emotion.includes('distressed')) {{
                        browOffset = -6;
                        browTension = 0.5;
                    }} else if (state.emotion.includes('confused')) {{
                        browOffset = -2;
                        browTension = 0.2;
                    }} else if (state.emotion.includes('frustrated')) {{
                        browOffset = -5;
                        browTension = 0.4;
                    }} else if (state.emotion.includes('terrified')) {{
                        browOffset = -8;
                        browTension = 0.6;
                    }}
                }}
                
                ctx.beginPath();
                ctx.moveTo(-browWidth, browY + browOffset);
                ctx.quadraticCurveTo(-browWidth/2, browY + browOffset - browHeight/2 - browTension * 5, 0, browY + browOffset - 2);
                ctx.strokeStyle = '#2c3e50';
                ctx.lineWidth = 3.5;
                ctx.lineCap = 'round';
                ctx.stroke();
                
                ctx.beginPath();
                ctx.moveTo(browWidth, browY + browOffset);
                ctx.quadraticCurveTo(browWidth/2, browY + browOffset - browHeight/2 - browTension * 5, 0, browY + browOffset - 2);
                ctx.strokeStyle = '#2c3e50';
                ctx.lineWidth = 3.5;
                ctx.stroke();
                ctx.restore();
                
                ctx.save();
                const eyeY = headY + 5;
                const eyeSpacing = 35;
                const eyeRadius = 18;
                
                blinkTimer += 0.016;
                let eyeOpen = 1;
                if (blinkTimer > 3 + Math.random() * 2) {{
                    isBlinking = true;
                }}
                if (isBlinking) {{
                    const blinkProgress = (blinkTimer - 3) / 0.15;
                    if (blinkProgress < 0.5) {{
                        eyeOpen = 1 - blinkProgress * 2;
                    }} else if (blinkProgress < 1) {{
                        eyeOpen = (blinkProgress - 0.5) * 2;
                    }} else {{
                        isBlinking = false;
                        blinkTimer = 0;
                        eyeOpen = 1;
                    }}
                }}
                
                if (state.hasConversation) {{
                    if (state.emotion.includes('pain') || state.animation === 'light_sensitive') {{
                        eyeOpen = Math.max(0.2, eyeOpen * 0.5 + Math.sin(time * 2) * 0.05);
                    }}
                }}
                
                if (state.hasConversation) {{
                    if (state.emotion.includes('confused') || state.emotion.includes('anxious')) {{
                        eyeDirection = Math.sin(time * 0.5) * 3;
                    }} else if (state.emotion.includes('pain')) {{
                        eyeDirection = Math.sin(time * 0.8) * 2 - 2;
                    }} else {{
                        eyeDirection = Math.sin(time * 0.2) * 1;
                    }}
                }} else {{
                    eyeDirection = Math.sin(time * 0.15) * 1.5;
                }}
                
                const leftEyeX = -eyeSpacing;
                ctx.beginPath();
                ctx.ellipse(leftEyeX, eyeY, eyeRadius, eyeRadius * eyeOpen, 0, 0, Math.PI * 2);
                ctx.fillStyle = '#ffffff';
                ctx.fill();
                ctx.strokeStyle = '#2c3e50';
                ctx.lineWidth = 1.5;
                ctx.stroke();
                
                const pupilSize = 7 * Math.min(1, eyeOpen);
                const pupilOffsetX = eyeDirection * 0.3;
                ctx.beginPath();
                ctx.arc(leftEyeX + pupilOffsetX, eyeY + 2, pupilSize, 0, Math.PI * 2);
                ctx.fillStyle = '#4a3728';
                ctx.fill();
                ctx.beginPath();
                ctx.arc(leftEyeX + pupilOffsetX + 3, eyeY - 2, 3, 0, Math.PI * 2);
                ctx.fillStyle = 'rgba(255,255,255,0.6)';
                ctx.fill();
                
                const rightEyeX = eyeSpacing;
                ctx.beginPath();
                ctx.ellipse(rightEyeX, eyeY, eyeRadius, eyeRadius * eyeOpen, 0, 0, Math.PI * 2);
                ctx.fillStyle = '#ffffff';
                ctx.fill();
                ctx.strokeStyle = '#2c3e50';
                ctx.lineWidth = 1.5;
                ctx.stroke();
                
                ctx.beginPath();
                ctx.arc(rightEyeX + pupilOffsetX, eyeY + 2, pupilSize, 0, Math.PI * 2);
                ctx.fillStyle = '#4a3728';
                ctx.fill();
                ctx.beginPath();
                ctx.arc(rightEyeX + pupilOffsetX + 3, eyeY - 2, 3, 0, Math.PI * 2);
                ctx.fillStyle = 'rgba(255,255,255,0.6)';
                ctx.fill();
                ctx.restore();
                
                ctx.save();
                ctx.globalAlpha = 0.15 + Math.sin(time * 0.5) * 0.05;
                ctx.beginPath();
                ctx.ellipse(-55, headY + 25, 20, 12, 0, 0, Math.PI * 2);
                ctx.fillStyle = '#f5b7b7';
                ctx.fill();
                
                ctx.beginPath();
                ctx.ellipse(55, headY + 25, 20, 12, 0, 0, Math.PI * 2);
                ctx.fillStyle = '#f5b7b7';
                ctx.fill();
                ctx.globalAlpha = 1;
                ctx.restore();
                
                ctx.save();
                ctx.beginPath();
                ctx.moveTo(-5, headY + 25);
                ctx.quadraticCurveTo(0, headY + 45, 5, headY + 25);
                ctx.strokeStyle = '#d4a574';
                ctx.lineWidth = 1.5;
                ctx.stroke();
                
                ctx.beginPath();
                ctx.arc(0, headY + 45, 4, 0, Math.PI, true);
                ctx.strokeStyle = '#d4a574';
                ctx.lineWidth = 1.5;
                ctx.stroke();
                ctx.restore();
                
                ctx.save();
                const mouthY = headY + 55;
                const mouthWidth = 30;
                
                let mouthOpenSize = 0;
                let mouthSmile = 0;
                
                if (state.hasConversation) {{
                    if (state.emotion.includes('pain')) {{
                        mouthOpenSize = 0.6 + Math.sin(time * 3) * 0.15;
                        mouthSmile = -0.1;
                    }} else if (state.emotion.includes('confused')) {{
                        mouthOpenSize = 0.3 + Math.sin(time * 0.8) * 0.1;
                        mouthSmile = -0.05;
                    }} else if (state.emotion.includes('worried') || state.emotion.includes('anxious')) {{
                        mouthOpenSize = 0.2 + Math.sin(time * 1.5) * 0.05;
                        mouthSmile = -0.08;
                    }} else if (state.emotion.includes('terrified')) {{
                        mouthOpenSize = 0.8;
                        mouthSmile = -0.1;
                    }} else if (state.emotion.includes('frustrated')) {{
                        mouthOpenSize = 0.4 + Math.sin(time * 2) * 0.1;
                        mouthSmile = -0.05;
                    }} else if (state.emotion.includes('nauseous')) {{
                        mouthOpenSize = 0.3;
                        mouthSmile = -0.15;
                    }} else {{
                        mouthOpenSize = 0.15 + Math.sin(time * 0.5) * 0.05;
                        mouthSmile = 0.02;
                    }}
                    
                    if (state.animation === 'speaking') {{
                        mouthOpenSize = 0.5 + Math.sin(time * 8) * 0.3;
                    }}
                }} else {{
                    mouthOpenSize = 0.05;
                    mouthSmile = 0.02;
                }}
                
                const mouthHeight = 8 + mouthOpenSize * 20;
                const mouthYOffset = mouthSmile * 5;
                
                ctx.beginPath();
                if (mouthOpenSize > 0.3) {{
                    ctx.ellipse(0, mouthY + mouthYOffset, mouthWidth, mouthHeight, 0, 0, Math.PI * 2);
                    ctx.fillStyle = '#4a1a1a';
                    ctx.fill();
                    ctx.strokeStyle = '#2c1810';
                    ctx.lineWidth = 1.5;
                    ctx.stroke();
                    
                    if (mouthOpenSize > 0.5) {{
                        ctx.beginPath();
                        ctx.ellipse(0, mouthY + mouthYOffset + 5, 12, 8, 0, 0, Math.PI * 2);
                        ctx.fillStyle = '#e8a0a0';
                        ctx.globalAlpha = 0.5;
                        ctx.fill();
                        ctx.globalAlpha = 1;
                    }}
                }} else {{
                    if (mouthSmile < 0) {{
                        ctx.beginPath();
                        ctx.arc(0, mouthY + 2 + mouthYOffset, mouthWidth, Math.PI + 0.2, Math.PI * 2 - 0.2);
                        ctx.strokeStyle = '#2c1810';
                        ctx.lineWidth = 2.5;
                        ctx.stroke();
                    }} else {{
                        ctx.beginPath();
                        ctx.arc(0, mouthY - 2 + mouthYOffset, mouthWidth, 0.2, Math.PI - 0.2);
                        ctx.strokeStyle = '#2c1810';
                        ctx.lineWidth = 2.5;
                        ctx.stroke();
                    }}
                }}
                ctx.restore();
                
                if (state.hasConversation && (state.emotion.includes('pain') || state.emotion.includes('distressed') || state.emotion.includes('terrified'))) {{
                    ctx.save();
                    ctx.globalAlpha = 0.08;
                    ctx.beginPath();
                    ctx.ellipse(-eyeSpacing, eyeY + 12, 18, 6, 0, 0, Math.PI * 2);
                    ctx.fillStyle = '#2c3e50';
                    ctx.fill();
                    
                    ctx.beginPath();
                    ctx.ellipse(eyeSpacing, eyeY + 12, 18, 6, 0, 0, Math.PI * 2);
                    ctx.fillStyle = '#2c3e50';
                    ctx.fill();
                    ctx.globalAlpha = 1;
                    ctx.restore();
                }}
                
                ctx.save();
                const handY = shoulderY - 40;
                
                let handGesture = 0;
                let handOpen = 0;
                
                if (state.hasConversation) {{
                    if (state.emotion.includes('pain')) {{
                        handGesture = Math.sin(time * 1.5) * 15 + 5;
                        handOpen = 0.3;
                    }} else if (state.emotion.includes('worried') || state.emotion.includes('anxious')) {{
                        handGesture = Math.sin(time * 0.8) * 10;
                        handOpen = 0.2;
                    }} else if (state.emotion.includes('confused')) {{
                        handGesture = Math.sin(time * 0.6) * 8;
                        handOpen = 0.4;
                    }} else if (state.emotion.includes('frustrated')) {{
                        handGesture = Math.sin(time * 1.2) * 12 + 5;
                        handOpen = 0.5;
                    }}
                }}
                
                const handXOffset = -80;
                ctx.shadowColor = 'rgba(0,0,0,0.04)';
                ctx.shadowBlur = 10;
                
                ctx.beginPath();
                ctx.ellipse(handXOffset + handGesture * 0.2, handY + 10 + handGesture * 0.1, 15, 20 + handOpen * 10, 0, 0, Math.PI * 2);
                ctx.fillStyle = '#f5d0b8';
                ctx.fill();
                ctx.shadowBlur = 0;
                ctx.restore();
                
                if (state.hasConversation && (state.emotion.includes('pain') || state.emotion.includes('distressed'))) {{
                    ctx.save();
                    ctx.globalAlpha = 0.15;
                    ctx.strokeStyle = '#2c3e50';
                    ctx.lineWidth = 0.8;
                    
                    ctx.beginPath();
                    ctx.moveTo(-20, headY - 50);
                    ctx.quadraticCurveTo(0, headY - 55, 20, headY - 50);
                    ctx.stroke();
                    
                    ctx.beginPath();
                    ctx.moveTo(-15, headY - 45);
                    ctx.quadraticCurveTo(0, headY - 50, 15, headY - 45);
                    ctx.stroke();
                    ctx.globalAlpha = 1;
                    ctx.restore();
                }}
                
                ctx.restore();
                ctx.restore();
                
                if (state.hasConversation && state.animation === 'speaking') {{
                    ctx.save();
                    ctx.globalAlpha = 0.3 + Math.sin(time * 4) * 0.1;
                    const bubbleX = cx + 120;
                    const bubbleY = cy - 80;
                    
                    ctx.beginPath();
                    ctx.ellipse(bubbleX, bubbleY, 60, 30, 0, 0, Math.PI * 2);
                    ctx.fillStyle = '#f8fafc';
                    ctx.fill();
                    ctx.strokeStyle = '#e2e8f0';
                    ctx.lineWidth = 1;
                    ctx.stroke();
                    
                    for (let i = 0; i < 3; i++) {{
                        const dotX = bubbleX - 20 + i * 20;
                        const dotY = bubbleY + Math.sin(time * 6 + i * 2) * 5;
                        ctx.beginPath();
                        ctx.arc(dotX, dotY, 4, 0, Math.PI * 2);
                        ctx.fillStyle = '#64748b';
                        ctx.fill();
                    }}
                    ctx.globalAlpha = 1;
                    ctx.restore();
                }}
                
                time += 0.016;
                requestAnimationFrame(drawAvatar);
            }}
            
            drawAvatar();
        </script>
    </body>
    </html>
    """
    
    # Calculate height
    if size == "large":
        canvas_height = 620
    elif size == "medium":
        canvas_height = 500
    else:
        canvas_height = 400
    
    components.html(html, height=canvas_height, scrolling=False)