import {AbsoluteFill, Composition} from 'remotion';

/** Technical gate slate only. NOT story artwork, approved design or synced video. */
const GateSlate = () => (
  <AbsoluteFill style={{backgroundColor: '#fff', color: '#222', justifyContent: 'center', alignItems: 'center', fontFamily: 'sans-serif'}}>
    <h1>NOT RENDER READY</h1>
    <p>Audio alignment and character / environment / key-scene approvals are pending.</p>
    <p>This single-frame infrastructure slate is not the Mithu story composition.</p>
  </AbsoluteFill>
);

export const Root = () => (
  <Composition id="InfrastructureGateOnly" component={GateSlate} durationInFrames={1} fps={30} width={1920} height={1080} />
);
