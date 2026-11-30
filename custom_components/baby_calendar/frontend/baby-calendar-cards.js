/*! Baby Calendar cards. MIT licence. https://github.com/mpadinhabrandao/ha-baby-calendar
 * Bundles Lit (https://lit.dev), BSD-3-Clause:
 * BSD 3-Clause License
 *
 * Copyright (c) 2017 Google LLC. All rights reserved.
 *
 * Redistribution and use in source and binary forms, with or without
 * modification, are permitted provided that the following conditions are met:
 *
 * 1. Redistributions of source code must retain the above copyright notice, this
 *    list of conditions and the following disclaimer.
 *
 * 2. Redistributions in binary form must reproduce the above copyright notice,
 *    this list of conditions and the following disclaimer in the documentation
 *    and/or other materials provided with the distribution.
 *
 * 3. Neither the name of the copyright holder nor the names of its
 *    contributors may be used to endorse or promote products derived from
 *    this software without specific prior written permission.
 *
 * THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
 * AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
 * IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
 * DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
 * FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
 * DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
 * SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
 * CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
 * OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
 * OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
 */
var U=globalThis,K=U.ShadowRoot&&(U.ShadyCSS===void 0||U.ShadyCSS.nativeShadow)&&"adoptedStyleSheets"in Document.prototype&&"replace"in CSSStyleSheet.prototype,rt=Symbol(),bt=new WeakMap,B=class{constructor(s,t,e){if(this._$cssResult$=!0,e!==rt)throw Error("CSSResult is not constructable. Use `unsafeCSS` or `css` instead.");this.cssText=s,this.t=t}get styleSheet(){let s=this.o,t=this.t;if(K&&s===void 0){let e=t!==void 0&&t.length===1;e&&(s=bt.get(t)),s===void 0&&((this.o=s=new CSSStyleSheet).replaceSync(this.cssText),e&&bt.set(t,s))}return s}toString(){return this.cssText}},yt=o=>new B(typeof o=="string"?o:o+"",void 0,rt),M=(o,...s)=>{let t=o.length===1?o[0]:s.reduce((e,i,r)=>e+(n=>{if(n._$cssResult$===!0)return n.cssText;if(typeof n=="number")return n;throw Error("Value passed to 'css' function must be a 'css' function result: "+n+". Use 'unsafeCSS' to pass non-literal values, but take care to ensure page security.")})(i)+o[r+1],o[0]);return new B(t,o,rt)},vt=(o,s)=>{if(K)o.adoptedStyleSheets=s.map(t=>t instanceof CSSStyleSheet?t:t.styleSheet);else for(let t of s){let e=document.createElement("style"),i=U.litNonce;i!==void 0&&e.setAttribute("nonce",i),e.textContent=t.cssText,o.appendChild(e)}},ot=K?o=>o:o=>o instanceof CSSStyleSheet?(s=>{let t="";for(let e of s.cssRules)t+=e.cssText;return yt(t)})(o):o;var{is:Wt,defineProperty:qt,getOwnPropertyDescriptor:Vt,getOwnPropertyNames:Gt,getOwnPropertySymbols:Jt,getPrototypeOf:Qt}=Object,z=globalThis,xt=z.trustedTypes,Yt=xt?xt.emptyScript:"",Xt=z.reactiveElementPolyfillSupport,R=(o,s)=>o,nt={toAttribute(o,s){switch(s){case Boolean:o=o?Yt:null;break;case Object:case Array:o=o==null?o:JSON.stringify(o)}return o},fromAttribute(o,s){let t=o;switch(s){case Boolean:t=o!==null;break;case Number:t=o===null?null:Number(o);break;case Object:case Array:try{t=JSON.parse(o)}catch{t=null}}return t}},wt=(o,s)=>!Wt(o,s),$t={attribute:!0,type:String,converter:nt,reflect:!1,useDefault:!1,hasChanged:wt};Symbol.metadata??=Symbol("metadata"),z.litPropertyMetadata??=new WeakMap;var v=class extends HTMLElement{static addInitializer(s){this._$Ei(),(this.l??=[]).push(s)}static get observedAttributes(){return this.finalize(),this._$Eh&&[...this._$Eh.keys()]}static createProperty(s,t=$t){if(t.state&&(t.attribute=!1),this._$Ei(),this.prototype.hasOwnProperty(s)&&((t=Object.create(t)).wrapped=!0),this.elementProperties.set(s,t),!t.noAccessor){let e=Symbol(),i=this.getPropertyDescriptor(s,e,t);i!==void 0&&qt(this.prototype,s,i)}}static getPropertyDescriptor(s,t,e){let{get:i,set:r}=Vt(this.prototype,s)??{get(){return this[t]},set(n){this[t]=n}};return{get:i,set(n){let c=i?.call(this);r?.call(this,n),this.requestUpdate(s,c,e)},configurable:!0,enumerable:!0}}static getPropertyOptions(s){return this.elementProperties.get(s)??$t}static _$Ei(){if(this.hasOwnProperty(R("elementProperties")))return;let s=Qt(this);s.finalize(),s.l!==void 0&&(this.l=[...s.l]),this.elementProperties=new Map(s.elementProperties)}static finalize(){if(this.hasOwnProperty(R("finalized")))return;if(this.finalized=!0,this._$Ei(),this.hasOwnProperty(R("properties"))){let t=this.properties,e=[...Gt(t),...Jt(t)];for(let i of e)this.createProperty(i,t[i])}let s=this[Symbol.metadata];if(s!==null){let t=litPropertyMetadata.get(s);if(t!==void 0)for(let[e,i]of t)this.elementProperties.set(e,i)}this._$Eh=new Map;for(let[t,e]of this.elementProperties){let i=this._$Eu(t,e);i!==void 0&&this._$Eh.set(i,t)}this.elementStyles=this.finalizeStyles(this.styles)}static finalizeStyles(s){let t=[];if(Array.isArray(s)){let e=new Set(s.flat(1/0).reverse());for(let i of e)t.unshift(ot(i))}else s!==void 0&&t.push(ot(s));return t}static _$Eu(s,t){let e=t.attribute;return e===!1?void 0:typeof e=="string"?e:typeof s=="string"?s.toLowerCase():void 0}constructor(){super(),this._$Ep=void 0,this.isUpdatePending=!1,this.hasUpdated=!1,this._$Em=null,this._$Ev()}_$Ev(){this._$ES=new Promise(s=>this.enableUpdating=s),this._$AL=new Map,this._$E_(),this.requestUpdate(),this.constructor.l?.forEach(s=>s(this))}addController(s){(this._$EO??=new Set).add(s),this.renderRoot!==void 0&&this.isConnected&&s.hostConnected?.()}removeController(s){this._$EO?.delete(s)}_$E_(){let s=new Map,t=this.constructor.elementProperties;for(let e of t.keys())this.hasOwnProperty(e)&&(s.set(e,this[e]),delete this[e]);s.size>0&&(this._$Ep=s)}createRenderRoot(){let s=this.shadowRoot??this.attachShadow(this.constructor.shadowRootOptions);return vt(s,this.constructor.elementStyles),s}connectedCallback(){this.renderRoot??=this.createRenderRoot(),this.enableUpdating(!0),this._$EO?.forEach(s=>s.hostConnected?.())}enableUpdating(s){}disconnectedCallback(){this._$EO?.forEach(s=>s.hostDisconnected?.())}attributeChangedCallback(s,t,e){this._$AK(s,e)}_$ET(s,t){let e=this.constructor.elementProperties.get(s),i=this.constructor._$Eu(s,e);if(i!==void 0&&e.reflect===!0){let r=(e.converter?.toAttribute!==void 0?e.converter:nt).toAttribute(t,e.type);this._$Em=s,r==null?this.removeAttribute(i):this.setAttribute(i,r),this._$Em=null}}_$AK(s,t){let e=this.constructor,i=e._$Eh.get(s);if(i!==void 0&&this._$Em!==i){let r=e.getPropertyOptions(i),n=typeof r.converter=="function"?{fromAttribute:r.converter}:r.converter?.fromAttribute!==void 0?r.converter:nt;this._$Em=i;let c=n.fromAttribute(t,r.type);this[i]=c??this._$Ej?.get(i)??c,this._$Em=null}}requestUpdate(s,t,e,i=!1,r){if(s!==void 0){let n=this.constructor;if(i===!1&&(r=this[s]),e??=n.getPropertyOptions(s),!((e.hasChanged??wt)(r,t)||e.useDefault&&e.reflect&&r===this._$Ej?.get(s)&&!this.hasAttribute(n._$Eu(s,e))))return;this.C(s,t,e)}this.isUpdatePending===!1&&(this._$ES=this._$EP())}C(s,t,{useDefault:e,reflect:i,wrapped:r},n){e&&!(this._$Ej??=new Map).has(s)&&(this._$Ej.set(s,n??t??this[s]),r!==!0||n!==void 0)||(this._$AL.has(s)||(this.hasUpdated||e||(t=void 0),this._$AL.set(s,t)),i===!0&&this._$Em!==s&&(this._$Eq??=new Set).add(s))}async _$EP(){this.isUpdatePending=!0;try{await this._$ES}catch(t){Promise.reject(t)}let s=this.scheduleUpdate();return s!=null&&await s,!this.isUpdatePending}scheduleUpdate(){return this.performUpdate()}performUpdate(){if(!this.isUpdatePending)return;if(!this.hasUpdated){if(this.renderRoot??=this.createRenderRoot(),this._$Ep){for(let[i,r]of this._$Ep)this[i]=r;this._$Ep=void 0}let e=this.constructor.elementProperties;if(e.size>0)for(let[i,r]of e){let{wrapped:n}=r,c=this[i];n!==!0||this._$AL.has(i)||c===void 0||this.C(i,void 0,r,c)}}let s=!1,t=this._$AL;try{s=this.shouldUpdate(t),s?(this.willUpdate(t),this._$EO?.forEach(e=>e.hostUpdate?.()),this.update(t)):this._$EM()}catch(e){throw s=!1,this._$EM(),e}s&&this._$AE(t)}willUpdate(s){}_$AE(s){this._$EO?.forEach(t=>t.hostUpdated?.()),this.hasUpdated||(this.hasUpdated=!0,this.firstUpdated(s)),this.updated(s)}_$EM(){this._$AL=new Map,this.isUpdatePending=!1}get updateComplete(){return this.getUpdateComplete()}getUpdateComplete(){return this._$ES}shouldUpdate(s){return!0}update(s){this._$Eq&&=this._$Eq.forEach(t=>this._$ET(t,this[t])),this._$EM()}updated(s){}firstUpdated(s){}};v.elementStyles=[],v.shadowRootOptions={mode:"open"},v[R("elementProperties")]=new Map,v[R("finalized")]=new Map,Xt?.({ReactiveElement:v}),(z.reactiveElementVersions??=[]).push("2.1.2");var ht=globalThis,At=o=>o,I=ht.trustedTypes,St=I?I.createPolicy("lit-html",{createHTML:o=>o}):void 0,Mt="$lit$",x=`lit$${Math.random().toFixed(9).slice(2)}$`,Rt="?"+x,Zt=`<${Rt}>`,C=document,P=()=>C.createComment(""),N=o=>o===null||typeof o!="object"&&typeof o!="function",mt=Array.isArray,te=o=>mt(o)||typeof o?.[Symbol.iterator]=="function",at=`[ 	
\f\r]`,D=/<(?:(!--|\/[^a-zA-Z])|(\/?[a-zA-Z][^>\s]*)|(\/?$))/g,Ct=/-->/g,Et=/>/g,A=RegExp(`>|${at}(?:([^\\s"'>=/]+)(${at}*=${at}*(?:[^ 	
\f\r"'\`<>=]|("|')|))|$)`,"g"),Tt=/'/g,kt=/"/g,Dt=/^(?:script|style|textarea|title)$/i,gt=o=>(s,...t)=>({_$litType$:o,strings:s,values:t}),l=gt(1),be=gt(2),ye=gt(3),E=Symbol.for("lit-noChange"),u=Symbol.for("lit-nothing"),Bt=new WeakMap,S=C.createTreeWalker(C,129);function Pt(o,s){if(!mt(o)||!o.hasOwnProperty("raw"))throw Error("invalid template strings array");return St!==void 0?St.createHTML(s):s}var ee=(o,s)=>{let t=o.length-1,e=[],i,r=s===2?"<svg>":s===3?"<math>":"",n=D;for(let c=0;c<t;c++){let a=o[c],d,m,p=-1,f=0;for(;f<a.length&&(n.lastIndex=f,m=n.exec(a),m!==null);)f=n.lastIndex,n===D?m[1]==="!--"?n=Ct:m[1]!==void 0?n=Et:m[2]!==void 0?(Dt.test(m[2])&&(i=RegExp("</"+m[2],"g")),n=A):m[3]!==void 0&&(n=A):n===A?m[0]===">"?(n=i??D,p=-1):m[1]===void 0?p=-2:(p=n.lastIndex-m[2].length,d=m[1],n=m[3]===void 0?A:m[3]==='"'?kt:Tt):n===kt||n===Tt?n=A:n===Ct||n===Et?n=D:(n=A,i=void 0);let b=n===A&&o[c+1].startsWith("/>")?" ":"";r+=n===D?a+Zt:p>=0?(e.push(d),a.slice(0,p)+Mt+a.slice(p)+x+b):a+x+(p===-2?c:b)}return[Pt(o,r+(o[t]||"<?>")+(s===2?"</svg>":s===3?"</math>":"")),e]},L=class o{constructor({strings:s,_$litType$:t},e){let i;this.parts=[];let r=0,n=0,c=s.length-1,a=this.parts,[d,m]=ee(s,t);if(this.el=o.createElement(d,e),S.currentNode=this.el.content,t===2||t===3){let p=this.el.content.firstChild;p.replaceWith(...p.childNodes)}for(;(i=S.nextNode())!==null&&a.length<c;){if(i.nodeType===1){if(i.hasAttributes())for(let p of i.getAttributeNames())if(p.endsWith(Mt)){let f=m[n++],b=i.getAttribute(p).split(x),w=/([.?@])?(.*)/.exec(f);a.push({type:1,index:r,name:w[2],strings:b,ctor:w[1]==="."?ct:w[1]==="?"?dt:w[1]==="@"?pt:k}),i.removeAttribute(p)}else p.startsWith(x)&&(a.push({type:6,index:r}),i.removeAttribute(p));if(Dt.test(i.tagName)){let p=i.textContent.split(x),f=p.length-1;if(f>0){i.textContent=I?I.emptyScript:"";for(let b=0;b<f;b++)i.append(p[b],P()),S.nextNode(),a.push({type:2,index:++r});i.append(p[f],P())}}}else if(i.nodeType===8)if(i.data===Rt)a.push({type:2,index:r});else{let p=-1;for(;(p=i.data.indexOf(x,p+1))!==-1;)a.push({type:7,index:r}),p+=x.length-1}r++}}static createElement(s,t){let e=C.createElement("template");return e.innerHTML=s,e}};function T(o,s,t=o,e){if(s===E)return s;let i=e!==void 0?t._$Co?.[e]:t._$Cl,r=N(s)?void 0:s._$litDirective$;return i?.constructor!==r&&(i?._$AO?.(!1),r===void 0?i=void 0:(i=new r(o),i._$AT(o,t,e)),e!==void 0?(t._$Co??=[])[e]=i:t._$Cl=i),i!==void 0&&(s=T(o,i._$AS(o,s.values),i,e)),s}var lt=class{constructor(s,t){this._$AV=[],this._$AN=void 0,this._$AD=s,this._$AM=t}get parentNode(){return this._$AM.parentNode}get _$AU(){return this._$AM._$AU}u(s){let{el:{content:t},parts:e}=this._$AD,i=(s?.creationScope??C).importNode(t,!0);S.currentNode=i;let r=S.nextNode(),n=0,c=0,a=e[0];for(;a!==void 0;){if(n===a.index){let d;a.type===2?d=new O(r,r.nextSibling,this,s):a.type===1?d=new a.ctor(r,a.name,a.strings,this,s):a.type===6&&(d=new ut(r,this,s)),this._$AV.push(d),a=e[++c]}n!==a?.index&&(r=S.nextNode(),n++)}return S.currentNode=C,i}p(s){let t=0;for(let e of this._$AV)e!==void 0&&(e.strings!==void 0?(e._$AI(s,e,t),t+=e.strings.length-2):e._$AI(s[t])),t++}},O=class o{get _$AU(){return this._$AM?._$AU??this._$Cv}constructor(s,t,e,i){this.type=2,this._$AH=u,this._$AN=void 0,this._$AA=s,this._$AB=t,this._$AM=e,this.options=i,this._$Cv=i?.isConnected??!0}get parentNode(){let s=this._$AA.parentNode,t=this._$AM;return t!==void 0&&s?.nodeType===11&&(s=t.parentNode),s}get startNode(){return this._$AA}get endNode(){return this._$AB}_$AI(s,t=this){s=T(this,s,t),N(s)?s===u||s==null||s===""?(this._$AH!==u&&this._$AR(),this._$AH=u):s!==this._$AH&&s!==E&&this._(s):s._$litType$!==void 0?this.$(s):s.nodeType!==void 0?this.T(s):te(s)?this.k(s):this._(s)}O(s){return this._$AA.parentNode.insertBefore(s,this._$AB)}T(s){this._$AH!==s&&(this._$AR(),this._$AH=this.O(s))}_(s){this._$AH!==u&&N(this._$AH)?this._$AA.nextSibling.data=s:this.T(C.createTextNode(s)),this._$AH=s}$(s){let{values:t,_$litType$:e}=s,i=typeof e=="number"?this._$AC(s):(e.el===void 0&&(e.el=L.createElement(Pt(e.h,e.h[0]),this.options)),e);if(this._$AH?._$AD===i)this._$AH.p(t);else{let r=new lt(i,this),n=r.u(this.options);r.p(t),this.T(n),this._$AH=r}}_$AC(s){let t=Bt.get(s.strings);return t===void 0&&Bt.set(s.strings,t=new L(s)),t}k(s){mt(this._$AH)||(this._$AH=[],this._$AR());let t=this._$AH,e,i=0;for(let r of s)i===t.length?t.push(e=new o(this.O(P()),this.O(P()),this,this.options)):e=t[i],e._$AI(r),i++;i<t.length&&(this._$AR(e&&e._$AB.nextSibling,i),t.length=i)}_$AR(s=this._$AA.nextSibling,t){for(this._$AP?.(!1,!0,t);s!==this._$AB;){let e=At(s).nextSibling;At(s).remove(),s=e}}setConnected(s){this._$AM===void 0&&(this._$Cv=s,this._$AP?.(s))}},k=class{get tagName(){return this.element.tagName}get _$AU(){return this._$AM._$AU}constructor(s,t,e,i,r){this.type=1,this._$AH=u,this._$AN=void 0,this.element=s,this.name=t,this._$AM=i,this.options=r,e.length>2||e[0]!==""||e[1]!==""?(this._$AH=Array(e.length-1).fill(new String),this.strings=e):this._$AH=u}_$AI(s,t=this,e,i){let r=this.strings,n=!1;if(r===void 0)s=T(this,s,t,0),n=!N(s)||s!==this._$AH&&s!==E,n&&(this._$AH=s);else{let c=s,a,d;for(s=r[0],a=0;a<r.length-1;a++)d=T(this,c[e+a],t,a),d===E&&(d=this._$AH[a]),n||=!N(d)||d!==this._$AH[a],d===u?s=u:s!==u&&(s+=(d??"")+r[a+1]),this._$AH[a]=d}n&&!i&&this.j(s)}j(s){s===u?this.element.removeAttribute(this.name):this.element.setAttribute(this.name,s??"")}},ct=class extends k{constructor(){super(...arguments),this.type=3}j(s){this.element[this.name]=s===u?void 0:s}},dt=class extends k{constructor(){super(...arguments),this.type=4}j(s){this.element.toggleAttribute(this.name,!!s&&s!==u)}},pt=class extends k{constructor(s,t,e,i,r){super(s,t,e,i,r),this.type=5}_$AI(s,t=this){if((s=T(this,s,t,0)??u)===E)return;let e=this._$AH,i=s===u&&e!==u||s.capture!==e.capture||s.once!==e.once||s.passive!==e.passive,r=s!==u&&(e===u||i);i&&this.element.removeEventListener(this.name,this,e),r&&this.element.addEventListener(this.name,this,s),this._$AH=s}handleEvent(s){typeof this._$AH=="function"?this._$AH.call(this.options?.host??this.element,s):this._$AH.handleEvent(s)}},ut=class{constructor(s,t,e){this.element=s,this.type=6,this._$AN=void 0,this._$AM=t,this.options=e}get _$AU(){return this._$AM._$AU}_$AI(s){T(this,s)}};var se=ht.litHtmlPolyfillSupport;se?.(L,O),(ht.litHtmlVersions??=[]).push("3.3.3");var Nt=(o,s,t)=>{let e=t?.renderBefore??s,i=e._$litPart$;if(i===void 0){let r=t?.renderBefore??null;e._$litPart$=i=new O(s.insertBefore(P(),r),r,void 0,t??{})}return i._$AI(o),i};var ft=globalThis,y=class extends v{constructor(){super(...arguments),this.renderOptions={host:this},this._$Do=void 0}createRenderRoot(){let s=super.createRenderRoot();return this.renderOptions.renderBefore??=s.firstChild,s}update(s){let t=this.render();this.hasUpdated||(this.renderOptions.isConnected=this.isConnected),super.update(s),this._$Do=Nt(t,this.renderRoot,this.renderOptions)}connectedCallback(){super.connectedCallback(),this._$Do?.setConnected(!0)}disconnectedCallback(){super.disconnectedCallback(),this._$Do?.setConnected(!1)}render(){return E}};y._$litElement$=!0,y.finalized=!0,ft.litElementHydrateSupport?.({LitElement:y});var ie=ft.litElementPolyfillSupport;ie?.({LitElement:y});(ft.litElementVersions??=[]).push("4.2.2");var re={diapers:"Diapers",wet:"Wet",dirty:"Dirty",both:"Both",stool_question:"Dirty diaper logged. What was it like?",stool_optional:`Optional: if you don't choose, it stays just "dirty".`,stool_type:"Consistency",stool_color:"Colour",close:"Close",stool_normal:"Normal",stool_soft:"Soft",stool_hard:"Hard",stool_diarrhea:"Diarrhoea",bottle:"Bottle",log_bottle:"Log bottle",less:"Less 10 ml",more:"More 10 ml",formula:"Formula",breast_milk:"Breast milk",breastfeeding:"Breastfeeding",left:"Left",right:"Right",start_left:"Start left",start_right:"Start right",stop:"Stop",last_feed:"Last feed \xB7 {time} ({ago})",feeding_since:"Feeding since {time}",pause:"pause {duration}",total:"{duration} in total",running:"running",no_feed:"No feed yet",sleep:"Sleep",fell_asleep:"Fell asleep",woke_up:"Woke up",asleep_since:"Asleep since {time}",medications:"Medications",nothing_due:"No dose due",due_now:"Due",given:"Given",schedule_times:"At {times}",schedule_interval:"Every {duration}",schedule_none:"No schedule",and:"and",next_dose:"Next {when}",tomorrow:"tomorrow",due_since:"since {time}",summary:"Summary",ate:"Ate",diaper:"Diaper",awake:"Awake",asleep:"Asleep",ago:"{duration} ago",never:"\u2014",today:"Today",diaper_changes:"Diapers",wet_dirty:"{wet} wet \xB7 {dirty} dirty",bottles:"Bottles",feeds:"Breastfeeding",sleeps:"Sleep",solids:"Solids",pumping:"Pumping",other:"Other entries",weight:"Weight",length:"Length",temperature:"Temperature",medication:"Medication",amount:"Amount",side:"Side",side_none:"Not specified",side_both:"Both",notes:"Notes",value:"Value",save:"Save",cancel:"Cancel",now:"Now",when:"When",minutes_ago:"{minutes} min ago",logged:"Logged: {what} at {time}",undo:"Undo",undone:"Undone",not_recorded:"Not recorded: {error}",baby_not_found:"Baby not found. Choose a baby in the card's settings.",no_baby:"Choose a baby in the card's settings.",tracker_off:"{tracker} is not enabled for {baby}.",baby:"Baby",show_all:"Show every active medication",dose_of:"Dose of {name}",diaper_wet:"wet diaper",diaper_dirty:"dirty diaper",diaper_both:"wet and dirty diaper",bottle_of:"bottle {amount} ml",feed_side:"breastfeeding {side}",sleep_entry:"sleep",weight_of:"weight {value} g",length_of:"length {value} cm",temperature_of:"temperature {value} \xB0C",pumping_of:"pumping {amount} ml",solids_entry:"solids",medication_of:"{name}"},oe={diapers:"Fraldas",wet:"Xixi",dirty:"Coc\xF3",both:"Os dois",stool_question:"Coc\xF3 registado. Como era?",stool_optional:'Opcional: se n\xE3o escolheres, fica s\xF3 "coc\xF3".',stool_type:"Consist\xEAncia",stool_color:"Cor",close:"Fechar",stool_normal:"Normal",stool_soft:"Mole",stool_hard:"Duro",stool_diarrhea:"Diarreia",bottle:"Biber\xE3o",log_bottle:"Registar biber\xE3o",less:"Menos 10 ml",more:"Mais 10 ml",formula:"F\xF3rmula",breast_milk:"Leite materno",breastfeeding:"Mama",left:"Esquerda",right:"Direita",start_left:"Come\xE7ar esquerda",start_right:"Come\xE7ar direita",stop:"Parar",last_feed:"\xDAltima mamada \xB7 {time} ({ago})",feeding_since:"Mamada desde as {time}",pause:"pausa {duration}",total:"{duration} no total",running:"a decorrer",no_feed:"Ainda sem mamadas",sleep:"Sono",fell_asleep:"Adormeceu",woke_up:"Acordou",asleep_since:"A dormir desde as {time}",medications:"Medicamentos",nothing_due:"Nenhuma dose por dar",due_now:"Por dar",given:"Dado",schedule_times:"\xC0s {times}",schedule_interval:"A cada {duration}",schedule_none:"Sem hor\xE1rio",and:"e",next_dose:"Pr\xF3xima {when}",tomorrow:"amanh\xE3",due_since:"desde {time}",summary:"Resumo",ate:"Comeu",diaper:"Fralda",awake:"Acordado",asleep:"A dormir",ago:"h\xE1 {duration}",never:"\u2014",today:"Hoje",diaper_changes:"Fraldas",wet_dirty:"{wet} xixi \xB7 {dirty} coc\xF3",bottles:"Biber\xF5es",feeds:"Mama",sleeps:"Sono",solids:"S\xF3lidos",pumping:"Extra\xE7\xE3o",other:"Outros registos",weight:"Peso",length:"Comprimento",temperature:"Temperatura",medication:"Medicamento",amount:"Quantidade",side:"Lado",side_none:"N\xE3o indicado",side_both:"Ambos",notes:"Notas",value:"Valor",save:"Guardar",cancel:"Cancelar",now:"Agora",when:"Quando",minutes_ago:"H\xE1 {minutes} min",logged:"Registado: {what} \xE0s {time}",undo:"Desfazer",undone:"Desfeito",not_recorded:"N\xE3o ficou registado: {error}",baby_not_found:"Beb\xE9 n\xE3o encontrado. Escolhe um beb\xE9 nas defini\xE7\xF5es do card.",no_baby:"Escolhe um beb\xE9 nas defini\xE7\xF5es do card.",tracker_off:"{tracker} n\xE3o est\xE1 ligado para {baby}.",baby:"Beb\xE9",show_all:"Mostrar todos os medicamentos ativos",dose_of:"Dose de {name}",diaper_wet:"fralda com xixi",diaper_dirty:"fralda com coc\xF3",diaper_both:"fralda com xixi e coc\xF3",bottle_of:"biber\xE3o {amount} ml",feed_side:"mama {side}",sleep_entry:"sono",weight_of:"peso {value} g",length_of:"comprimento {value} cm",temperature_of:"temperatura {value} \xB0C",pumping_of:"extra\xE7\xE3o {amount} ml",solids_entry:"s\xF3lidos",medication_of:"{name}"};function F(o){return o?.toLowerCase().startsWith("pt")?"pt":"en"}function h(o,s,t={}){return(o==="pt"?oe:re)[s].replace(/\{(\w+)\}/g,(i,r)=>r in t?String(t[r]):`{${r}}`)}var H=60,j=3600;function _(o){let s=Math.max(0,Math.round(o/H));if(s<60)return`${s} min`;let t=Math.floor(s/60),e=s%60;return e?`${t} h ${e} min`:`${t} h`}function W(o){let s=Math.max(0,Math.floor(o)),t=Math.floor(s/j),e=Math.floor(s%j/H),i=s%H,r=n=>String(n).padStart(2,"0");return t?`${t}:${r(e)}:${r(i)}`:`${r(e)}:${r(i)}`}function $(o,s){return o.toLocaleTimeString(s==="pt"?"pt-PT":"en-GB",{hour:"2-digit",minute:"2-digit"})}function Lt(o,s){if(o.type==="times"&&o.times?.length){let t=o.times,e=t.length===1?t[0]:`${t.slice(0,-1).join(", ")} ${h(s,"and")} ${t[t.length-1]}`;return h(s,"schedule_times",{times:e})}return o.type==="interval"&&o.hours?h(s,"schedule_interval",{duration:_(o.hours*j)}):h(s,"schedule_none")}function Ot(o,s,t){let e=$(o,t),i=c=>new Date(c.getFullYear(),c.getMonth(),c.getDate()),r=Math.round((i(o).getTime()-i(s).getTime())/(24*j*1e3)),n=e;return r===1?n=`${h(t,"tomorrow")} ${e}`:r>1&&(n=`${o.toLocaleDateString(t==="pt"?"pt-PT":"en-GB",{weekday:"short"})} ${e}`),h(t,"next_dose",{when:n})}function ne(o,s,t){return h(t,"ago",{duration:_((s.getTime()-o.getTime())/1e3)})}function ae(o,s){return o==="left"?h(s,"left"):o==="right"?h(s,"right"):h(s,"side_none")}function Ht(o,s,t){if(!o.length)return null;let e=new Date(o[0].start),i=o[o.length-1].end===null,r=[],n=0;o.forEach((d,m)=>{if(m>0){let b=new Date(o[m-1].end??o[m-1].start),w=(new Date(d.start).getTime()-b.getTime())/1e3;w>=H&&r.push(h(t,"pause",{duration:_(w)}))}let p=ae(d.side,t);if(d.end===null){r.push(`${p} ${h(t,"running")}`);return}let f=(new Date(d.end).getTime()-new Date(d.start).getTime())/1e3;n+=f,r.push(`${p} ${_(f)}`)}),o.length>1&&!i&&r.push(h(t,"total",{duration:_(n)}));let c=$(e,t);return{heading:i?h(t,"feeding_since",{time:c}):h(t,"last_feed",{time:c,ago:ne(e,s,t)}),line:r.join(" \xB7 ")}}function Ut(o,s){if(o)return new Date(s.getTime()-o*H*1e3).toISOString()}var Kt=[0,5,10,15,20,30,45,60,90,120];var q=class{constructor(){this.last=new Map}allow(s,t=Date.now()){let e=this.last.get(s);return e!==void 0&&t-e<3e3?!1:(this.last.set(s,t),!0)}};var _t=new WeakMap;function V(o,s){let t=_t.get(o);if(!t){let i={babies:null,listeners:new Set,unsubscribe:null};i.unsubscribe=o.subscribeMessage(r=>{i.babies=r.babies,i.listeners.forEach(n=>n(r.babies))},{type:"baby_calendar/subscribe_babies"}),_t.set(o,i),t=i}let e=t;return e.listeners.add(s),e.babies&&s(e.babies),()=>{e.listeners.delete(s),e.listeners.size||(_t.delete(o),e.unsubscribe?.then(i=>i()).catch(()=>{}))}}var le=6e4,g=class extends y{constructor(){super(...arguments);this._babies=null;this._minutesAgo=0;this._undo=null;this._error=null;this._now=Date.now();this._guard=new q;this.tracker=null;this.logs=!0;this.accent="var(--primary-color)";this._timerMs=null}static{this.properties={hass:{attribute:!1},_config:{state:!0},_babies:{state:!0},_minutesAgo:{state:!0},_undo:{state:!0},_error:{state:!0},_now:{state:!0}}}setConfig(t){this._config=t}getCardSize(){return 3}getGridOptions(){return{columns:12,min_columns:6}}static getConfigElement(){return document.createElement("baby-calendar-card-editor")}static getStubConfig(){return{baby:""}}get language(){return F(this.hass?.locale?.language??this.hass?.language)}text(t,e){return h(this.language,t,e)}get baby(){return this._babies?.find(t=>t.device_id===this._config?.baby)}entity(t,e){let i=t.entities[e];return i?this.hass?.states[i]:void 0}connectedCallback(){super.connectedCallback(),this._watch()}disconnectedCallback(){super.disconnectedCallback(),this._stopWatching?.(),this._stopWatching=void 0,this._setTimer(null)}updated(t){t.has("hass")&&this._watch(),this._setTimer(this.tickMs())}tickMs(){return this._undo?1e3:null}_setTimer(t){this._timer!==void 0&&t===this._timerMs||(this._timer!==void 0&&window.clearInterval(this._timer),this._timer=void 0,this._timerMs=t,!(t===null||!this.isConnected)&&(this._timer=window.setInterval(()=>{this._now=Date.now(),this._undo&&this._undo.expires<=this._now&&(this._undo=null)},t)))}_watch(){this._stopWatching||!this.hass||!this.isConnected||(this._stopWatching=V(this.hass.connection,t=>{this._babies=t}))}async call(t,e,i,r=!1){return(await this.hass.connection.sendMessagePromise({type:"call_service",domain:t,service:e,service_data:i,return_response:r}))?.response??null}async log(t,e,i,r){let n=this.baby;if(!n||!this._guard.allow(t))return!1;let c=Ut(this._minutesAgo,new Date);try{let a=await this.call("baby_calendar",e,{device_id:n.device_id,...i,...c?{time:c}:{}},!0);this._minutesAgo=0,this._error=null;let d=a?.event_id;return d&&this.showUndo(d,r,c?new Date(c):new Date),!0}catch(a){return this.showError(a),!1}}async act(t,e){if(!this._guard.allow(t))return!1;try{return await e(),this._error=null,!0}catch(i){return this.showError(i),!1}}showUndo(t,e,i){this._undo={eventId:t,text:this.text("logged",{what:e,time:$(i,this.language)}),expires:Date.now()+le}}showError(t){let e=t?.message??(typeof t=="string"?t:String(t));this._error=this.text("not_recorded",{error:e})}async _undoLast(){let t=this._undo;if(t)try{await this.call("baby_calendar","delete_event",{event_id:t.eventId}),this._undo=null,this._error=null}catch(e){this.showError(e)}}render(){let t=this._message();return l`<ha-card style="--bc-accent: ${this.accent}">
      <div class="header">
        <h2>${this.text(this.titleKey)}</h2>
        ${this.logs&&!t?this._renderChip():u}
      </div>
      ${t?l`<p class="message">${t}</p>`:l`<div class="body">${this.renderBody(this.baby)}</div>`}
      ${this._undo&&!t?l`<div class="undo" role="status">
            <span>${this._undo.text}</span>
            <button class="undo-button" @click=${this._undoLast}>${this.text("undo")}</button>
          </div>`:u}
      ${this._error?l`<p class="error" role="alert">${this._error}</p>`:u}
    </ha-card>`}_message(){if(!this._config?.baby)return this.text("no_baby");if(this._babies===null)return" ";let t=this.baby;return t?this.tracker&&!t.trackers.includes(this.tracker)?this.text("tracker_off",{tracker:this.text(this.titleKey),baby:t.name}):null:this.text("baby_not_found")}_renderChip(){return l`<label class="chip">
      <span class="visually-hidden">${this.text("when")}</span>
      <select
        .value=${String(this._minutesAgo)}
        @change=${t=>{this._minutesAgo=Number(t.target.value)}}
      >
        ${Kt.map(t=>l`<option value=${t} ?selected=${t===this._minutesAgo}>
              ${t?this.text("minutes_ago",{minutes:t}):this.text("now")}
            </option>`)}
      </select>
    </label>`}static{this.styles=M`
    :host {
      display: block;
    }
    ha-card {
      padding: 12px 16px 16px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      height: 100%;
      box-sizing: border-box;
      color: var(--primary-text-color);
    }
    .header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      min-height: 40px;
    }
    h2 {
      margin: 0;
      font-size: 16px;
      font-weight: 600;
      color: var(--primary-text-color);
    }
    .body {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .message {
      margin: 0;
      color: var(--secondary-text-color);
    }
    .row {
      display: grid;
      grid-template-columns: repeat(var(--columns, 3), minmax(0, 1fr));
      gap: 8px;
    }
    .big {
      min-height: 56px;
      border: none;
      border-radius: var(--ha-card-border-radius, 12px);
      background: color-mix(in srgb, var(--bc-accent) 22%, transparent);
      color: var(--primary-text-color);
      font: inherit;
      font-size: 16px;
      font-weight: 600;
      cursor: pointer;
      padding: 8px;
    }
    .big:hover {
      background: color-mix(in srgb, var(--bc-accent) 32%, transparent);
    }
    .big.active {
      outline: 2px solid var(--bc-accent);
      background: color-mix(in srgb, var(--bc-accent) 38%, transparent);
    }
    .big:focus-visible,
    .small:focus-visible,
    select:focus-visible {
      outline: 2px solid var(--primary-color);
      outline-offset: 2px;
    }
    .small {
      min-height: 44px;
      border: 1px solid var(--divider-color, rgba(127, 127, 127, 0.3));
      border-radius: 22px;
      background: transparent;
      color: var(--primary-text-color);
      font: inherit;
      font-size: 14px;
      padding: 0 14px;
      cursor: pointer;
    }
    .small.selected {
      background: color-mix(in srgb, var(--bc-accent) 22%, transparent);
      border-color: var(--bc-accent);
      font-weight: 600;
    }
    .amount {
      display: grid;
      grid-template-columns: 56px minmax(0, 1fr) 56px;
      gap: 8px;
    }
    .step {
      font-size: 24px;
    }
    .value {
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 28px;
      font-weight: 700;
      font-variant-numeric: tabular-nums;
    }
    .big.primary {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      background: var(--bc-accent);
      color: var(--text-primary-color, #fff);
      font-size: 17px;
    }
    .big.primary:hover {
      background: color-mix(in srgb, var(--bc-accent) 85%, black);
    }
    .choices {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }
    .stack {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 2px;
    }
    .time {
      font-size: 22px;
      font-weight: 700;
      font-variant-numeric: tabular-nums;
    }
    .line {
      font-size: 15px;
      font-weight: 500;
    }
    .medication {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 8px 8px 8px 12px;
      border-radius: 12px;
      background: color-mix(in srgb, var(--primary-text-color) 6%, transparent);
    }
    .medication.due {
      background: color-mix(in srgb, var(--bc-accent) 14%, transparent);
      border: 1px solid var(--bc-accent);
    }
    .medication .what {
      flex-grow: 1;
    }
    .medication .label {
      font-size: 13px;
      color: var(--secondary-text-color);
    }
    .medication .name {
      font-size: 16px;
      font-weight: 600;
    }
    .medication .schedule {
      font-size: 13px;
      color: var(--secondary-text-color);
    }
    .medication .schedule span {
      white-space: nowrap;
    }
    .given {
      min-width: 96px;
    }
    .form {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .field {
      display: flex;
      flex-direction: column;
      gap: 4px;
      font-size: 14px;
      color: var(--secondary-text-color);
    }
    .field input,
    .field select {
      min-height: 44px;
      font: inherit;
      font-size: 16px;
      color: var(--primary-text-color);
      background: var(--card-background-color, transparent);
      border: 1px solid var(--divider-color, rgba(127, 127, 127, 0.3));
      border-radius: 10px;
      padding: 0 10px;
    }
    .question {
      display: flex;
      flex-direction: column;
      gap: 8px;
      padding: 12px;
      border-radius: 12px;
      border: 1px solid var(--bc-accent);
      background: color-mix(in srgb, var(--bc-accent) 10%, transparent);
    }
    .ask {
      margin: 0;
      font-weight: 600;
    }
    .hint {
      margin: 0;
      font-size: 13px;
      color: var(--secondary-text-color);
    }
    .question-head {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 8px;
    }
    .close {
      min-width: 40px;
      min-height: 40px;
      margin: -8px -8px 0 0;
      border: none;
      border-radius: 20px;
      background: transparent;
      color: var(--secondary-text-color);
      font-size: 22px;
      line-height: 1;
      cursor: pointer;
    }
    .label {
      margin: 0;
      font-size: 13px;
      color: var(--secondary-text-color);
    }
    .colors {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }
    .color {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      min-height: 44px;
      padding: 0 14px 0 10px;
      border-radius: 22px;
      border: 1px solid var(--divider-color, rgba(127, 127, 127, 0.3));
      background: var(--card-background-color, transparent);
      color: var(--primary-text-color);
      font: inherit;
      font-size: 15px;
      cursor: pointer;
    }
    .swatch {
      width: 20px;
      height: 20px;
      border-radius: 50%;
      border: 1px solid color-mix(in srgb, var(--primary-text-color) 30%, transparent);
      flex: none;
    }
    .chip select {
      min-height: 40px;
      border-radius: 20px;
      border: 1px solid var(--divider-color, rgba(127, 127, 127, 0.3));
      background: var(--card-background-color, transparent);
      color: var(--primary-text-color);
      font: inherit;
      font-size: 14px;
      padding: 0 12px;
    }
    .undo {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding: 6px 6px 6px 12px;
      border-radius: 12px;
      background: color-mix(in srgb, var(--primary-text-color) 10%, transparent);
      font-size: 14px;
    }
    .undo-button {
      min-height: 40px;
      border: none;
      border-radius: 10px;
      background: color-mix(in srgb, var(--primary-text-color) 16%, transparent);
      color: var(--primary-text-color);
      font: inherit;
      font-weight: 600;
      padding: 0 14px;
      cursor: pointer;
    }
    .error {
      margin: 0;
      color: var(--error-color, #db4437);
      font-size: 14px;
    }
    .visually-hidden {
      position: absolute;
      width: 1px;
      height: 1px;
      overflow: hidden;
      clip: rect(0 0 0 0);
    }
    .facts {
      display: grid;
      grid-template-columns: repeat(var(--columns, 3), minmax(0, 1fr));
      gap: 8px;
    }
    .fact {
      border-radius: 12px;
      padding: 10px 12px;
      background: color-mix(in srgb, var(--primary-text-color) 6%, transparent);
    }
    .fact .label {
      font-size: 13px;
      color: var(--secondary-text-color);
    }
    .fact .value {
      font-size: 18px;
      font-weight: 600;
    }
    .fact .detail {
      font-size: 13px;
      color: var(--secondary-text-color);
    }
  `}};var zt=10,It=["formula","breast_milk"],G=class extends g{constructor(){super(...arguments);this.tracker="bottle";this.titleKey="bottle";this.accent="var(--blue-color, #2196f3)";this._pending=null}static{this.properties={...g.properties,_pending:{state:!0}}}amount(t){let e=Number(this.entity(t,"bottle_amount")?.state),i=Number.isFinite(e)?e:0;return this._pending!==null&&this._pending===i&&(this._pending=null),this._pending??i}async setAmount(t,e){let i=this.entity(t,"bottle_amount"),r=Number(i?.attributes.max??500),n=Math.min(r,Math.max(0,e));this._pending=n;try{await this.call("number","set_value",{entity_id:t.entities.bottle_amount,value:n}),this._error=null}catch(c){this._pending=null,this.showError(c)}}renderBody(t){let e=this.amount(t),i=this.entity(t,"bottle_content")?.state;return l`
      <div class="amount">
        <button
          class="big step"
          aria-label=${this.text("less")}
          @click=${()=>this.setAmount(t,e-zt)}
        >
          −
        </button>
        <div class="value" aria-live="polite">${e} ml</div>
        <button
          class="big step"
          aria-label=${this.text("more")}
          @click=${()=>this.setAmount(t,e+zt)}
        >
          +
        </button>
      </div>
      <div class="choices">
        ${It.map(r=>l`<button
            class="small ${i===r?"selected":""}"
            aria-pressed=${i===r?"true":"false"}
            @click=${()=>this.act(`bottle_content_${r}`,()=>this.call("select","select_option",{entity_id:t.entities.bottle_content,option:r}))}
          >
            ${this.text(r)}
          </button>`)}
      </div>
      <button
        class="big primary"
        @click=${()=>this.log("bottle","log_bottle",{amount:e,...i&&It.includes(i)?{content:i}:{}},this.text("bottle_of",{amount:e}))}
      >
        <ha-icon icon="mdi:baby-bottle-outline"></ha-icon>
        <span>${this.text("log_bottle")}</span>
      </button>
    `}};var ce=["left","right"],J=class extends g{constructor(){super(...arguments);this.tracker="breastfeeding";this.titleKey="breastfeeding";this.accent="var(--pink-color, #e91e63)"}running(t){let e=this.entity(t,"breastfeeding_timer");if(e?.state!=="on"||!e.attributes.started_at)return null;let i=this.entity(t,"breastfeeding_last");return{side:i?.attributes.in_progress?i.attributes.side??null:null,start:new Date(e.attributes.started_at)}}tickMs(){let t=this.baby;return t&&this.running(t)?1e3:super.tickMs()??3e4}async tap(t,e){let i=this.running(t),r=this.text("feed_side",{side:this.text(e).toLowerCase()});if(i&&i.side===e){await this.log(`stop_${e}`,"stop_breastfeeding",{},r);return}i&&!await this.act(`stop_${i.side}`,()=>this.call("baby_calendar","stop_breastfeeding",{device_id:t.device_id}))||await this.log(`start_${e}`,"start_breastfeeding",{side:e},r)}renderBody(t){let e=this.running(t),i=new Date(this._now),r=this.entity(t,"breastfeeding_last")?.attributes.feed??[],n=Ht(r,i,this.language);return l`
      <div class="row" style="--columns: 2">
        ${ce.map(c=>{let a=e?.side===c;return l`<button
            class="big ${a?"active":""}"
            @click=${()=>this.tap(t,c)}
          >
            ${a?l`<span class="stack">
                  <span>${this.text("stop")} · ${this.text(c).toLowerCase()}</span>
                  <span class="time"
                    >${W((i.getTime()-e.start.getTime())/1e3)}</span
                  >
                </span>`:this.text(`start_${c}`)}
          </button>`})}
      </div>
      <div class="fact">
        ${n?l`<div class="label">${n.heading}</div>
              <div class="line">${n.line}</div>`:l`<div class="label">${this.text("no_feed")}</div>`}
      </div>
    `}};var de=["wet","dirty","both"],pe=["normal","soft","hard","diarrhea"],jt="baby-calendar-stool-closed";function Ft(){try{return JSON.parse(window.localStorage.getItem(jt)??"{}")??{}}catch{return{}}}function ue(o){try{window.localStorage.setItem(jt,JSON.stringify(o))}catch{}}var Q=class extends g{constructor(){super(...arguments);this.tracker="diaper";this.titleKey="diapers";this.accent="var(--amber-color, #ffc107)";this._closed=Ft()}renderBody(t){return l`
      <div class="row">
        ${de.map(e=>l`<button
            class="big"
            @click=${()=>this.log(`diaper_${e}`,"log_diaper",{content:e},this.text(`diaper_${e}`))}
          >
            ${this.text(e)}
          </button>`)}
      </div>
      ${this.renderQuestion(t)}
    `}renderQuestion(t){let e=this.entity(t,"stool_prompt");if(e?.state!=="on")return"";let i=this.entity(t,"diaper_last")?.state??"";if(this._closed[t.entry_id]===i)return"";let r=e.attributes.needs_type!==!1,n=(t.stool_colors??[]).filter(a=>t.entities[`stool_color_${a.id}`]),c=e.attributes.needs_color!==!1&&n.length>0;return!r&&!c?"":l`<div class="question" role="group" aria-label=${this.text("stool_question")}>
      <div class="question-head">
        <p class="ask">${this.text("stool_question")}</p>
        <button
          class="close"
          aria-label=${this.text("close")}
          title=${this.text("close")}
          @click=${()=>this.close(t,i)}
        >
          ×
        </button>
      </div>
      ${r?l`<p class="label">${this.text("stool_type")}</p>
            <div class="row" style="--columns: 2">
              ${pe.map(a=>l`<button
                  class="big"
                  @click=${()=>this.press(`stool_${a}`,t.entities[`stool_${a}`])}
                >
                  ${this.text(`stool_${a}`)}
                </button>`)}
            </div>`:""}
      ${c?l`<p class="label">${this.text("stool_color")}</p>
            <div class="colors">
              ${n.map(a=>l`<button
                  class="color"
                  @click=${()=>this.press(`stool_color_${a.id}`,t.entities[`stool_color_${a.id}`])}
                >
                  <span class="swatch" style="background: ${a.swatch}"></span>${a.name}
                </button>`)}
            </div>`:""}
      <p class="hint">${this.text("stool_optional")}</p>
    </div>`}press(t,e){e&&this.act(t,()=>this.call("button","press",{entity_id:e}))}close(t,e){this._closed={...Ft(),[t.entry_id]:e},ue(this._closed),this.requestUpdate()}};var Y={weight:{unit:"g",step:"1",what:"weight_of"},length:{unit:"cm",step:"0.5",what:"length_of"},temperature:{unit:"\xB0C",step:"0.1",what:"temperature_of"}},X=class extends g{constructor(){super(...arguments);this.titleKey="other";this.accent="var(--teal-color, #009688)";this._open=null;this._values={}}static{this.properties={...g.properties,_open:{state:!0},_values:{state:!0}}}forms(t){let e=["weight","length","temperature","solids","pumping"].filter(i=>t.trackers.includes(i));return t.medications.length&&e.push("medication"),e}value(t){return this._values[t]??""}setValue(t,e){this._values={...this._values,[t]:e}}async save(t,e){let i=!1;if(e in Y){let r=Number(this.value("value").replace(",","."));i=await this.log(e,`log_${e}`,{value:r},this.text(Y[e].what,{value:this.value("value")}))}else if(e==="solids"){let r=this.value("notes").trim();i=await this.log(e,"log_solids",r?{notes:r}:{},r||this.text("solids_entry"))}else if(e==="pumping"){let r=Number(this.value("amount")),n=this.value("side");i=await this.log(e,"log_pumping",{amount:r,...n?{side:n}:{}},this.text("pumping_of",{amount:r}))}else{let r=this.value("medication")||t.medications[0]?.name;i=await this.log(e,"log_medication",{medication:r},r)}i&&(this._open=null,this._values={})}renderBody(t){let e=this.forms(t);return l`
      <div class="row" style="--columns: 2">
        ${e.map(i=>l`<button
            class="big ${this._open===i?"active":""}"
            aria-expanded=${this._open===i?"true":"false"}
            @click=${()=>{this._open=this._open===i?null:i,this._values={}}}
          >
            ${this.text(i)}
          </button>`)}
      </div>
      ${this._open?this.renderForm(t,this._open):u}
    `}renderForm(t,e){let i=(n,c,a={})=>l`<label class="field">
        <span>${this.text(c)}${a.unit?` (${a.unit})`:""}</span>
        <input
          name=${n}
          type=${a.type??"text"}
          inputmode=${a.inputmode??"text"}
          step=${a.step??"any"}
          .value=${this.value(n)}
          @input=${d=>this.setValue(n,d.target.value)}
        />
      </label>`,r;if(e in Y){let{unit:n,step:c}=Y[e];r=i("value","value",{inputmode:"decimal",step:c,unit:n})}else e==="solids"?r=i("notes","notes"):e==="pumping"?r=l`${i("amount","amount",{type:"number",inputmode:"numeric",step:"1",unit:"ml"})}
        <label class="field">
          <span>${this.text("side")}</span>
          <select
            name="side"
            @change=${n=>this.setValue("side",n.target.value)}
          >
            <option value="">${this.text("side_none")}</option>
            <option value="left">${this.text("left")}</option>
            <option value="right">${this.text("right")}</option>
            <option value="both">${this.text("side_both")}</option>
          </select>
        </label>`:r=l`<label class="field">
        <span>${this.text("medication")}</span>
        <select
          name="medication"
          @change=${n=>this.setValue("medication",n.target.value)}
        >
          ${t.medications.map(n=>l`<option value=${n.name}>${n.name}</option>`)}
        </select>
      </label>`;return l`<form
      class="form"
      @submit=${n=>{n.preventDefault(),this.save(t,e)}}
    >
      ${r}
      <div class="choices">
        <button class="small selected" type="submit">${this.text("save")}</button>
        <button
          class="small"
          type="button"
          @click=${()=>{this._open=null,this._values={}}}
        >
          ${this.text("cancel")}
        </button>
      </div>
    </form>`}};var Z=class extends g{constructor(){super(...arguments);this.titleKey="medications";this.accent="var(--red-color, #f44336)"}due(t){let e=t.entities.due;return!!(e&&this.hass?.states[e]?.state==="on")}nextDose(t){let e=t.entities.next_dose,i=e?this.hass?.states[e]?.state:void 0,r=i?new Date(i):null;return r&&!Number.isNaN(r.getTime())?r:null}dueLabel(t){let e=this.text("due_now");return t?`${e} \xB7 ${this.text("due_since",{time:$(t,this.language)})}`:e}scheduleLine(t,e,i){let r=Lt(t.schedule??{type:"none"},this.language);return e&&!i?l`<span>${r}</span> · <span>${Ot(e,new Date,this.language)}</span>`:l`<span>${r}</span>`}renderBody(t){let e=this._config?.show_all?t.medications:t.medications.filter(i=>this.due(i));return e.length?l`${e.map(i=>{let r=this.due(i),n=this.nextDose(i);return l`<div class="medication ${r?"due":""}">
        <div class="what">
          ${r?l`<div class="label">${this.dueLabel(n)}</div>`:""}
          <div class="name">
            ${i.name}${i.dose?l` · ${i.dose}`:""}
          </div>
          <div class="schedule">${this.scheduleLine(i,n,r)}</div>
        </div>
        <button
          class="big given"
          @click=${()=>this.log(`med_${i.id}`,"log_medication",{medication:i.name},i.name)}
        >
          ${this.text("given")}
        </button>
      </div>`})}`:l`<p class="hint">${this.text("nothing_due")}</p>`}};var tt=class extends g{constructor(){super(...arguments);this.tracker="sleep";this.titleKey="sleep";this.accent="var(--deep-purple-color, #673ab7)"}asleepSince(t){let e=this.entity(t,"sleep_timer");return e?.state==="on"&&e.attributes.started_at?new Date(e.attributes.started_at):null}tickMs(){let t=this.baby;return t&&this.asleepSince(t)?1e3:super.tickMs()}renderBody(t){let e=this.asleepSince(t);if(!e)return l`<button
        class="big"
        @click=${()=>this.log("sleep_start","start_sleep",{},this.text("sleep_entry"))}
      >
        ${this.text("fell_asleep")}
      </button>`;let i=(this._now-e.getTime())/1e3;return l`
      <button
        class="big active"
        @click=${()=>this.log("sleep_stop","stop_sleep",{},this.text("sleep_entry"))}
      >
        <span class="stack">
          <span>${this.text("woke_up")}</span>
          <span class="time">${W(i)}</span>
        </span>
      </button>
      <p class="hint">
        ${this.text("asleep_since",{time:$(e,this.language)})}
      </p>
    `}};var et=class extends g{constructor(){super(...arguments);this.titleKey="summary";this.logs=!1}tickMs(){return 3e4}since(t){if(!t||t==="unknown"||t==="unavailable")return this.text("never");let e=(this._now-new Date(t).getTime())/1e3;return this.text("ago",{duration:_(e)})}renderBody(t){let e=[],i=this.entity(t,"last_feed");i&&e.push(this.fact("ate",this.since(i.state)));let r=this.entity(t,"diaper_last");r&&e.push(this.fact("diaper",this.since(r.state)));let n=this.entity(t,"sleep_timer");if(n?.state==="on"&&n.attributes.started_at){let c=(this._now-new Date(n.attributes.started_at).getTime())/1e3;e.push(this.fact("asleep",_(c)))}else{let c=this.entity(t,"awake_since");c&&e.push(this.fact("awake",this.since(c.state)))}return l`<div class="facts" style="--columns: ${e.length||1}">${e}</div>`}fact(t,e){return l`<div class="fact">
      <div class="label">${this.text(t)}</div>
      <div class="value">${e}</div>
    </div>`}};var st=class extends g{constructor(){super(...arguments);this.titleKey="today";this.logs=!1}number(t,e){let i=this.entity(t,e)?.state,r=Number(i);return i===void 0||!Number.isFinite(r)?null:r}totals(t){let e=n=>this.number(t,n),i=n=>String(Math.round(n??0)),r=[];return e("diaper_changes_today")!==null&&r.push({label:"diaper_changes",value:i(e("diaper_changes_today")),detail:this.text("wet_dirty",{wet:i(e("diaper_wet_today")),dirty:i(e("diaper_dirty_today"))})}),e("bottle_count_today")!==null&&r.push({label:"bottles",value:i(e("bottle_count_today")),detail:`${i(e("bottle_ml_today"))} ml`}),e("breastfeeding_feeds_today")!==null&&r.push({label:"feeds",value:i(e("breastfeeding_feeds_today")),detail:_((e("breastfeeding_duration_today")??0)*60)}),e("sleep_duration_today")!==null&&r.push({label:"sleeps",value:_((e("sleep_duration_today")??0)*60),detail:`${i(e("sleep_count_today"))}\xD7`}),e("solids_count_today")!==null&&r.push({label:"solids",value:i(e("solids_count_today"))}),e("pumping_count_today")!==null&&r.push({label:"pumping",value:i(e("pumping_count_today")),detail:`${i(e("pumping_ml_today"))} ml`}),r}renderBody(t){return l`<div class="facts" style="--columns: 2">
      ${this.totals(t).map(e=>l`<div class="fact">
          <div class="label">${this.text(e.label)}</div>
          <div class="value">${e.value}</div>
          ${e.detail?l`<div class="detail">${e.detail}</div>`:""}
        </div>`)}
    </div>`}};var it=class extends y{constructor(){super(...arguments);this._babies=[]}static{this.properties={hass:{attribute:!1},_config:{state:!0},_babies:{state:!0}}}setConfig(t){this._config=t}connectedCallback(){super.connectedCallback(),this._watch()}disconnectedCallback(){super.disconnectedCallback(),this._stop?.(),this._stop=void 0}updated(){this._watch()}_watch(){this._stop||!this.hass||!this.isConnected||(this._stop=V(this.hass.connection,t=>{this._babies=t}))}_change(t){let e={...this._config,...t};this._config=e,this.dispatchEvent(new CustomEvent("config-changed",{detail:{config:e},bubbles:!0,composed:!0}))}render(){let t=F(this.hass?.locale?.language??this.hass?.language),e=this._config?.type==="custom:baby-calendar-medication-card";return l`
      <label>
        <span>${h(t,"baby")}</span>
        <select
          @change=${i=>this._change({baby:i.target.value})}
        >
          <option value="" ?selected=${!this._config?.baby}>—</option>
          ${this._babies.map(i=>l`<option value=${i.device_id} ?selected=${i.device_id===this._config?.baby}>
                ${i.name}
              </option>`)}
        </select>
      </label>
      ${e?l`<label class="check">
            <input
              type="checkbox"
              .checked=${!!this._config?.show_all}
              @change=${i=>this._change({show_all:i.target.checked})}
            />
            <span>${h(t,"show_all")}</span>
          </label>`:""}
    `}static{this.styles=M`
    :host {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    label {
      display: flex;
      flex-direction: column;
      gap: 4px;
      color: var(--primary-text-color);
    }
    label.check {
      flex-direction: row;
      align-items: center;
    }
    select {
      min-height: 44px;
      font: inherit;
      color: var(--primary-text-color);
      background: var(--card-background-color, transparent);
      border: 1px solid var(--divider-color, rgba(127, 127, 127, 0.3));
      border-radius: 8px;
      padding: 0 8px;
    }
  `}};var he=[["baby-calendar-diaper-card",Q,"Baby Calendar: diapers","Wet, dirty or both, and the stool type."],["baby-calendar-bottle-card",G,"Baby Calendar: bottle","A bottle with its amount and content."],["baby-calendar-breastfeeding-card",J,"Baby Calendar: breastfeeding","Left and right, and the last feed."],["baby-calendar-sleep-card",tt,"Baby Calendar: sleep","Fell asleep and woke up."],["baby-calendar-medication-card",Z,"Baby Calendar: medications","Doses due, with Given."],["baby-calendar-summary-card",et,"Baby Calendar: summary","Since the last feed, diaper and sleep."],["baby-calendar-today-card",st,"Baby Calendar: today","The day's totals."],["baby-calendar-entry-card",X,"Baby Calendar: other entries","Weight, length, temperature, solids, pumping, a dose."]];customElements.get("baby-calendar-card-editor")||customElements.define("baby-calendar-card-editor",it);window.customCards=window.customCards??[];for(let[o,s,t,e]of he)customElements.get(o)||(customElements.define(o,s),window.customCards.push({type:o,name:t,description:e,preview:!1}));export{he as CARDS};
