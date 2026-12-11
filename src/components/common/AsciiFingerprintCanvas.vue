<script setup lang="ts">
import { ref, watch, onMounted, onUnmounted } from 'vue';

export type AsciiSizeTier = 'compact' | 'balanced' | 'dense' | 'auto';
const props = withDefaults(defineProps<{ progress: number; interactive?: boolean; sizeTier?: AsciiSizeTier; active?: boolean }>(),
  { progress: 0, interactive: true, sizeTier: 'auto', active: true });
const emit = defineEmits<{ (e: 'tier-change', tier: 'compact' | 'balanced' | 'dense', cols: number, rows: number): void }>();
const canvasRef = ref<HTMLCanvasElement | null>(null);
const wrapperRef = ref<HTMLElement | null>(null);
const animationState = ref<'running' | 'paused' | 'reduced'>('paused');
let animationFrameId = 0;
let mouseX = .5, mouseY = .5, hoverTarget = 0, hoverAmount = 0;

// Parametric art direction. All geometry remains in fingerprint-local space.
const FINGERPRINT_MODEL = {
  maskAspect: .70,
  minutiae: [[-.28,.04,1],[.32,.18,-1],[-.18,.48,-1],[.22,-.43,1]] as Array<[number,number,number]>,
  portraitCenter: { x: .5, y: .5 },
  landscapeCenter: { x: .5, y: .5 }
} as const;

const PAD_MODEL = {
  density: .68,
  mobileDensity: .58,
  minAlpha: .14,
  maxAlpha: .46,
  edgeJitter: .025,
  seed: 19.73
} as const;

const SCATTER_MODEL = {
  density: .28,
  radius: .06,
  alpha: .34,
  seed: 73.19,
  mobileScale: .64,
  escape: .72
} as const;

// Tabler Icons `fingerprint`, MIT License, authored by Paweł Kuna.
// Source: https://github.com/tabler/tabler-icons/blob/main/icons/outline/fingerprint.svg
const TABLER_FINGERPRINT_PATHS = [
  'M18.9 7a8 8 0 0 1 1.1 5v1a6 6 0 0 0 .8 3',
  'M8 11a4 4 0 0 1 8 0v1a10 10 0 0 0 2 6',
  'M12 11v2a14 14 0 0 0 2.5 8',
  'M8 15a18 18 0 0 0 1.8 6',
  'M4.9 19a22 22 0 0 1 -.9 -7v-1a8 8 0 0 1 12 -6.95'
] as const;

interface Sample { nx:number; ny:number; finger:number; circle:number; ridge:number; scatter:number; circlePhase:number; theta:number; defect:number }
const clamp = (v:number, min=0, max=1) => Math.max(min, Math.min(max, v));
function smoothstep(a:number,b:number,v:number) { const t=clamp((v-a)/(b-a)); return t*t*(3-2*t); }

function initAsciiEngine() {
  const canvasElement=canvasRef.value;
  const wrapperElement=wrapperRef.value;
  if (!canvasElement || !wrapperElement) return null;
  const context=canvasElement.getContext('2d',{alpha:true}); if (!context) return null;
  const canvas:HTMLCanvasElement=canvasElement;
  const wrapper:HTMLElement=wrapperElement;
  const ctx:CanvasRenderingContext2D=context;
  let width=0,height=0,dpr=1,cols=70,rows=46,charWidth=10,charHeight=13,fontSize=11;
  let artWidth=0,artHeight=0,centerX=0,centerY=0,ridgeFrequency=20,samples:Sample[]=[];
  let ridgeBounds={left:0,top:0,right:0,bottom:0};
  let ambientStrength=0,ambientEdgeReach=0,gridBudget=12000;
  let isIntersecting=true,time=0,resizeRafId=0;
  const motionQuery=window.matchMedia('(prefers-reduced-motion: reduce)'); let reduceMotion=motionQuery.matches;
  const hoverQuery=window.matchMedia('(hover: hover) and (pointer: fine)');let fineHover=hoverQuery.matches;
  const shouldAnimate=()=>props.active&&isIntersecting&&!document.hidden&&!reduceMotion;
  function cancelLoop(){ if(animationFrameId) cancelAnimationFrame(animationFrameId); animationFrameId=0; }
  function scheduleRender(){ if(!shouldAnimate()||animationFrameId)return; animationState.value='running'; animationFrameId=requestAnimationFrame(()=>render()); }
  function syncRenderState(staticFrame=false){ cancelLoop(); animationState.value=reduceMotion?'reduced':shouldAnimate()?'running':'paused'; if(staticFrame)render(false); else scheduleRender(); }
  function onPointerMove(event:PointerEvent){
    if(!props.interactive||!fineHover||event.pointerType!=='mouse'){hoverTarget=0;return;}
    const rect=wrapper.getBoundingClientRect(),inside=event.clientX>=rect.left&&event.clientX<=rect.right&&event.clientY>=rect.top&&event.clientY<=rect.bottom;
    if(!inside){hoverTarget=0;return;}
    mouseX=(event.clientX-rect.left)/rect.width;mouseY=(event.clientY-rect.top)/rect.height;hoverTarget=1;scheduleRender();
  }
  function onPointerOut(event:PointerEvent){if(!event.relatedTarget)hoverTarget=0;}

  function anatomicalBoundary(x:number,y:number){
    const organic=PAD_MODEL.edgeJitter*(Math.sin(y*9.2+x*3.4)+Math.sin(x*13.1-y*2.7)*.6);
    if(y<-.1)return Math.hypot(x*1.15,(y+.1)*1.1)+organic;
    const side=Math.abs(x*1.15),bottom=Math.max(0,(y-.75)*1.5);
    return Math.hypot(side,bottom)+organic;
  }

  function buildRidgeTexture(){
    const texture=document.createElement('canvas');texture.width=240;texture.height=300;
    const textureContext=texture.getContext('2d');if(!textureContext)return null;
    const textureCtx:CanvasRenderingContext2D=textureContext;
    // Keep rounded path caps away from the sampling boundary. The official
    // geometry occupies approximately x=4..21 / y=3..21 in its 24px viewBox.
    const safeInset=24,iconScale=Math.min((texture.width-safeInset*2)/18,(texture.height-safeInset*2)/20);
    const originX=texture.width*.5-12*iconScale;
    const originY=texture.height*.5-12*iconScale;
    textureCtx.setTransform(iconScale,0,0,iconScale,originX,originY);
    textureCtx.strokeStyle='#fff';textureCtx.lineWidth=1.35;textureCtx.lineCap='round';textureCtx.lineJoin='round';
    TABLER_FINGERPRINT_PATHS.forEach(path=>textureCtx.stroke(new Path2D(path)));
    textureCtx.resetTransform();

    return {pixels:textureCtx.getImageData(0,0,texture.width,texture.height).data,width:texture.width,height:texture.height};
  }

  function buildSamples(){
    samples=new Array(cols*rows);
    const ridgeTexture=buildRidgeTexture();
    const minutiae=FINGERPRINT_MODEL.minutiae;
    let ridgeLeft=canvas.width,ridgeTop=canvas.height,ridgeRight=0,ridgeBottom=0;
    for(let row=0;row<rows;row++)for(let col=0;col<cols;col++){
      const px=(col+.5)*charWidth,py=(row+.5)*charHeight,nx=(px-centerX)/(artWidth*.5),ny=(py-centerY)/(artHeight*.5);
      let defect=0; for(const [mx,my,sign] of minutiae) defect+=sign*(1-smoothstep(.02,.13,Math.hypot(nx-mx,ny-my)));
      let ridge=0,scatter=0;
      if(ridgeTexture&&Math.abs(nx)<=1&&Math.abs(ny)<=1){
        const tx=Math.round((nx*.5+.5)*(ridgeTexture.width-1)),ty=Math.round((ny*.5+.5)*(ridgeTexture.height-1));let sum=0,peak=0,count=0;
        for(let oy=-1;oy<=1;oy++)for(let ox=-1;ox<=1;ox++){const sx=tx+ox,sy=ty+oy;if(sx<0||sy<0||sx>=ridgeTexture.width||sy>=ridgeTexture.height)continue;const alpha=ridgeTexture.pixels[(sy*ridgeTexture.width+sx)*4+3];sum+=alpha;peak=Math.max(peak,alpha);count++;}
        ridge=(peak/255)*.48+(sum/(255*Math.max(1,count)))*.52;
        if(ridge>.12){ridgeLeft=Math.min(ridgeLeft,px-charWidth*.5);ridgeTop=Math.min(ridgeTop,py-charHeight*.5);ridgeRight=Math.max(ridgeRight,px+charWidth*.5);ridgeBottom=Math.max(ridgeBottom,py+charHeight*.5);}
        if(ridge<.12){
          const adaptive=width<640?SCATTER_MODEL.mobileScale:1,radius=Math.max(4,Math.round(ridgeTexture.height*SCATTER_MODEL.radius*adaptive));let nearest=radius+1;
          for(let oy=-radius;oy<=radius;oy++)for(let ox=-radius;ox<=radius;ox++){
            const distance=Math.hypot(ox,oy);if(distance>=nearest||distance>radius)continue;
            const sx=tx+ox,sy=ty+oy;if(sx<0||sy<0||sx>=ridgeTexture.width||sy>=ridgeTexture.height)continue;
            if(ridgeTexture.pixels[(sy*ridgeTexture.width+sx)*4+3]>96)nearest=distance;
          }
          if(nearest<=radius)scatter=1-smoothstep(0,radius,nearest);
        }
      }
      samples[row*cols+col]={nx,ny,theta:0,finger:anatomicalBoundary(nx,ny),circle:Math.hypot(nx,ny),
        ridge,scatter,circlePhase:Math.hypot(nx,ny)*ridgeFrequency*.92,defect};
    }
    ridgeBounds={left:ridgeLeft,top:ridgeTop,right:ridgeRight,bottom:ridgeBottom};
  }
  function resize(){
    const rect=wrapper.getBoundingClientRect(); if(!rect.width||!rect.height)return;
    width=rect.width;height=rect.height;dpr=Math.min(window.devicePixelRatio||1,2);canvas.width=Math.round(width*dpr);canvas.height=Math.round(height*dpr);
    const areaMetric=Math.sqrt(width*height),fluidScale=clamp((areaMetric-420)/1020),fluidCurve=fluidScale*fluidScale*(3-2*fluidScale);
    const cell=clamp(Math.min(width,height)/72,5.8,9); cols=Math.max(34,Math.floor(width/cell));rows=Math.max(22,Math.floor(height/(cell*1.22)));
    gridBudget=Math.round(8500+(16000-8500)*fluidCurve);const budget=Math.min(1,Math.sqrt(gridBudget/(cols*rows)));cols=Math.max(34,Math.floor(cols*budget));rows=Math.max(22,Math.floor(rows*budget));
    charWidth=canvas.width/cols;charHeight=canvas.height/rows;fontSize=Math.max(7,Math.floor(Math.min(charHeight*.9,charWidth*1.55)));
    const landscape=width/height>1.35&&height<620,artRatio=FINGERPRINT_MODEL.maskAspect;
    const heightRatio=landscape ? .78 : .64+.34*fluidCurve,widthRatio=.88;
    const safeCells=width<640?1.5:2;
    artHeight=Math.min(canvas.height*heightRatio,canvas.width*widthRatio/artRatio,canvas.height-safeCells*2*charHeight,(canvas.width-safeCells*2*charWidth)/artRatio);artWidth=artHeight*artRatio;
    centerX=canvas.width*.5;centerY=canvas.height*.5;ambientEdgeReach=.28+.72*smoothstep(600,1100,width);ambientStrength=.62+.38*fluidCurve;ridgeFrequency=clamp(artHeight/charHeight*.62,13,25);buildSamples();
    const tier=width<640||height<480?'compact':width<1024||height<720?'balanced':'dense';
    Object.assign(wrapper.dataset,{cols:String(cols),rows:String(rows),artWidth:String(Math.round(artWidth/dpr)),artHeight:String(Math.round(artHeight/dpr)),artCenterX:String(Math.round(centerX/dpr)),artCenterY:String(Math.round(centerY/dpr)),ambientEdge:String(ambientEdgeReach.toFixed(2)),gridBudget:String(gridBudget),cellWidth:(charWidth/dpr).toFixed(2),cellHeight:(charHeight/dpr).toFixed(2),ridgeLeft:(ridgeBounds.left/dpr).toFixed(2),ridgeTop:(ridgeBounds.top/dpr).toFixed(2),ridgeRight:(ridgeBounds.right/dpr).toFixed(2),ridgeBottom:(ridgeBounds.bottom/dpr).toFixed(2),safeCells:String(safeCells)});
    emit('tier-change',tier,cols,rows);syncRenderState(true);
  }
  const ASCII_RAMP=" .'`,:;i1tfLCG08@";
  function cellNoise(row:number,col:number){const value=Math.sin((row+1)*91.7+(col+1)*47.3)*43758.5453;return value-Math.floor(value);}
  function scatterNoise(row:number,col:number){const value=Math.sin((row+SCATTER_MODEL.seed)*37.1+(col+1)*83.7)*15731.743;return value-Math.floor(value);}
  function padNoise(row:number,col:number){const value=Math.sin((row+PAD_MODEL.seed)*53.3+(col+1)*29.9)*24631.417;return value-Math.floor(value);}
  function glyphFor(strength:number,noise:number){
    const adjusted=clamp(strength+(noise-.5)*.34);
    return ASCII_RAMP[Math.min(ASCII_RAMP.length-1,Math.floor(adjusted*ASCII_RAMP.length))]||'.';
  }
  function render(loop=true){
    animationFrameId=0;if(!canvas.width)return;time+=.028;hoverAmount=reduceMotion?hoverTarget:hoverAmount+(hoverTarget-hoverAmount)*.14;if(hoverAmount<.002)hoverAmount=0;ctx.clearRect(0,0,canvas.width,canvas.height);
    const prog=clamp(props.progress),morph=smoothstep(.28,.66,prog),waves=smoothstep(.65,.97,prog),opacity=prog>.94?1-smoothstep(.94,1,prog):1;
    ctx.globalAlpha=opacity;ctx.font=`${fontSize}px "IBM Plex Mono", "Courier New", monospace`;ctx.textAlign='center';ctx.textBaseline='middle';
    const scanY=prog<.05?Math.sin(time*.9)*.72:prog*2.35-1.18,mx=(mouseX*canvas.width-centerX)/(artWidth*.5),my=(mouseY*canvas.height-centerY)/(artHeight*.5);
    for(let row=0;row<rows;row++)for(let col=0;col<cols;col++){
      const s=samples[row*cols+col];if(!s)continue;const boundary=s.finger*(1-morph)+s.circle*morph;let wave=0;
      if(waves>.01)for(let i=0;i<4;i++){const local=waves*1.55-i*.21;if(local>0&&local<1.3)wave=Math.max(wave,(1-smoothstep(0,.075,Math.abs(s.circle-(.34+local*1.22))))*(1-smoothstep(1.15,2,s.circle)));}
      const viewportX=(col+.5)/cols,viewportY=(row+.5)/rows,viewportEdge=Math.min(viewportX,1-viewportX,viewportY,1-viewportY);
      const ambientNoise=scatterNoise(row+17,col+31),ambientMask=ambientNoise<(.16+.12*ambientStrength);
      const edgeGate=ambientEdgeReach+(1-ambientEdgeReach)*smoothstep(0,.15,viewportEdge);
      const drift=reduceMotion?.5:.5+.5*Math.sin(time*.42+row*.31+col*.17),echo=.5+.5*Math.cos(s.circle*11+s.nx*1.35);
      const horizontalBand=Math.pow(.5+.5*Math.cos(viewportY*34+Math.sin(viewportX*9)*1.8+(reduceMotion?0:time*.18)),7);
      const sideDistance=Math.abs(viewportX-.5),artHalf=(artWidth/canvas.width)*.5,centralProtection=.08+.92*smoothstep(Math.min(.42,artHalf*.78),Math.min(.49,artHalf+(.08+.05*ambientStrength)),sideDistance);
      const hudProtection=(viewportY<.12||viewportY>.74) ? .32 : 1,cluster=ambientNoise<.055?(.08+.07*drift):0;
      const lateralHover=hoverAmount*centralProtection*(1-smoothstep(.04,.48,Math.hypot(viewportX-mouseX,viewportY-mouseY)))*.07;
      const ambientBase=ambientMask?(.085+.10*echo+.055*drift):0;
      const ambient=(ambientBase+horizontalBand*.16+cluster+lateralHover)*ambientStrength*edgeGate*centralProtection*hudProtection*(1-waves);
      if(boundary>1.08&&wave<.08&&ambient<.10)continue;const circleRidge=Math.pow((Math.cos(s.circlePhase)+1)*.5,3.3);
      const regionNoise=scatterNoise(Math.floor(row/3),Math.floor(col/4)),wear=.58+regionNoise*.42;
      const shortGap=s.ridge>.16&&padNoise(row,col)<.045&&Math.sin(s.nx*31+s.ny*19)>-.15;
      const erodedRidge=(shortGap?0:s.ridge*wear)*(1-morph)+circleRidge*morph,edge=boundary<1?1-smoothstep(.88,1,boundary):0;
      const noise=cellNoise(row,col),debrisNoise=scatterNoise(row,col),massNoise=padNoise(row,col),debrisActive=s.ridge<.14&&s.scatter>0&&debrisNoise<(SCATTER_MODEL.density*(width<640?SCATTER_MODEL.mobileScale:1));
      const scanProximity=1-smoothstep(.02,.22,Math.abs(s.ny-scanY));
      const debris=debrisActive?s.scatter*SCATTER_MODEL.alpha*(1-morph)*(1-waves)*(.62+scanProximity*.38):0;
      const padDensity=width<640?PAD_MODEL.mobileDensity:PAD_MODEL.density,padActive=s.finger<1.025&&massNoise<padDensity;
      const padEdge=1-smoothstep(.84,1.04,s.finger),padFlow=.5+.5*Math.sin(s.ny*8.4+s.nx*3.1+noise*1.4);
      const pad=padActive?(PAD_MODEL.minAlpha+padFlow*(PAD_MODEL.maxAlpha-PAD_MODEL.minAlpha))*padEdge*(1-morph)*(1-waves):0;
      let lum=Math.max(erodedRidge*edge*(1-waves),pad,ambient)+debris+wave*waves+(1-smoothstep(.015,.085,Math.abs(s.ny-scanY)))*.34*edge*(1-waves);
      const localRadius=width<900?.46:.38,hoverDistance=Math.hypot(s.nx-mx,s.ny-my),hoverInfluence=hoverAmount*(1-smoothstep(0,localRadius,hoverDistance));
      if(props.interactive)lum+=hoverInfluence*(.10+.06*noise);lum=clamp(lum);if(lum<.10)continue;
      if(morph<.55&&lum<.58&&noise<.065)continue;
      ctx.fillStyle=ambient>=pad&&ambient>=erodedRidge?`rgba(72,102,88,${clamp(.16+ambient*.9)})`:debrisActive&&erodedRidge<.1?`rgba(94,153,111,${clamp(.18+s.scatter*.36)})`:padActive&&erodedRidge<.12?`rgba(76,110,91,${clamp(.42+padFlow*.38)})`:lum>.78?'#fff':lum>.46?'#9ACBA8':lum>.25?'#5E996F':'#36434F';
      const escape=(debrisActive?SCATTER_MODEL.escape*(scanProximity*.45+morph):0);
      const vx=s.nx-mx,vy=s.ny-my,inverse=Math.max(.001,Math.hypot(vx,vy)),direction=debrisActive?1:-1;
      const interactionMotion=reduceMotion?0:hoverInfluence*(debrisActive?.42:.20)*direction;
      const tangent=(noise-.5)*hoverInfluence*.24;
      const dx=(debrisNoise-.5)*charWidth*escape+(vx/inverse*interactionMotion-vy/inverse*tangent)*charWidth;
      const dy=(noise-.5)*charHeight*escape+(vy/inverse*interactionMotion+vx/inverse*tangent)*charHeight;
      const angle=Math.atan2(vy,vx),alignedGlyph=hoverInfluence>.72&&erodedRidge>.34&&noise>.58?(['-','/','|','\\'][Math.round((((angle+Math.PI)/(Math.PI*2))*4))%4]||'|'):glyphFor(lum,noise);
      ctx.fillText(alignedGlyph,(col+.5)*charWidth+dx,(row+.5)*charHeight+dy);
    } if(loop)scheduleRender();
    Object.assign(wrapper.dataset,{hoverState:hoverAmount>.03?'active':'idle',hoverMotion:reduceMotion?'static':'fluid'});
  }
  function scheduleResize(){if(resizeRafId)return;resizeRafId=requestAnimationFrame(()=>{resizeRafId=0;resize();});}
  const resizeObserver=new ResizeObserver(scheduleResize),intersectionObserver=new IntersectionObserver(([entry])=>{isIntersecting=entry?.isIntersecting??false;syncRenderState(isIntersecting);},{threshold:.01});
  const onVisibility=()=>syncRenderState(!document.hidden),onMotion=(event:MediaQueryListEvent)=>{reduceMotion=event.matches;syncRenderState(true);},onHoverCapability=(event:MediaQueryListEvent)=>{fineHover=event.matches;if(!fineHover)hoverTarget=0;};
  resizeObserver.observe(wrapper);intersectionObserver.observe(wrapper);document.addEventListener('visibilitychange',onVisibility);window.addEventListener('pointermove',onPointerMove,{passive:true});window.addEventListener('pointerout',onPointerOut,{passive:true});motionQuery.addEventListener('change',onMotion);hoverQuery.addEventListener('change',onHoverCapability);resize();
  return {cleanup(){if(resizeRafId)cancelAnimationFrame(resizeRafId);resizeObserver.disconnect();intersectionObserver.disconnect();cancelLoop();document.removeEventListener('visibilitychange',onVisibility);window.removeEventListener('pointermove',onPointerMove);window.removeEventListener('pointerout',onPointerOut);motionQuery.removeEventListener('change',onMotion);hoverQuery.removeEventListener('change',onHoverCapability);},resize:scheduleResize,syncRenderState};
}
let engineHandle:ReturnType<typeof initAsciiEngine>=null;
watch(()=>props.sizeTier,()=>engineHandle?.resize());watch(()=>props.active,()=>engineHandle?.syncRenderState(true));watch(()=>props.progress,()=>engineHandle?.syncRenderState(true));
onMounted(()=>{engineHandle=initAsciiEngine();});onUnmounted(()=>engineHandle?.cleanup());
</script>

<template><div ref="wrapperRef" class="ascii-fingerprint-wrapper" :data-animation-state="animationState" role="img" aria-label="Animação ASCII conceitual de uma impressão digital transformando-se em um selo e ondas"><canvas ref="canvasRef" class="ascii-canvas" aria-hidden="true"></canvas></div></template>
<style scoped>
.ascii-fingerprint-wrapper{position:absolute;inset:0;width:100%;height:100%;overflow:hidden;contain:strict;pointer-events:none;touch-action:pan-y;user-select:none}.ascii-canvas{width:100%;height:100%;display:block}
</style>
