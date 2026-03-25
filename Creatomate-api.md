Create a video by template
This example show how to use the API to generate a video or image based on a template from your project.
Step 1
Create a template

Start by creating a new template in your account. You can create your own templates using the online editor.
For this example, we'll use one of the pre-made templates. Click the Open in editor button below to copy an example template into your account:
Open in editor

Step 2
Render a video or image

Generating a video or image is as simple as sending an API request to https://api.creatomate.com/v2/renders.
Select the template using the template_id parameter. Replace content inside the template with the modifications parameter. Here, we're replacing the elements named Primary-Text and Background-Video.

curl -X POST https://api.creatomate.com/v2/renders \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer e4e5140455394854a8fa03069949a79a731ed485975a01587e385dd3736c1b4fa2b807f3588d552946d8a4a98ea7dfd3" \
     -d '{
  "template_id": "YOUR_TEMPLATE_ID_HERE",
  "modifications": {
    "Primary-Text": "This text is placed in the video",
    "Background-Video": "https://cdn.creatomate.com/demo/video1.mp4"
  }
}'
Step 3
Change any template attribute

Any aspect of the template can be overridden through the modifications parameter.
Use dot notation to change specific attributes; refer to the element's name, followed by a dot and the RenderScript property you want to replace. This example sets the font_family of a text element to Montserrat.
It is even possible to remove elements, as demonstrated by how the outro scene is removed entirely.

curl -X POST https://api.creatomate.com/v2/renders \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer e4e5140455394854a8fa03069949a79a731ed485975a01587e385dd3736c1b4fa2b807f3588d552946d8a4a98ea7dfd3" \
     -d '{
  "template_id": "YOUR_TEMPLATE_ID_HERE",
  "modifications": {
    "Primary-Text.font_family": "Montserrat",
    "Secondary-Text.time": 4.53,
    "Background-Color-2.fill_color": "#c3c615",
    "Outro-Composition": {}
  }
}'
Step 4
Use RenderScript for more flexibility

Some situations require more control over the output than a template can provide. Think about a video whose scenes are completely dynamic. These cases can be handled using RenderScript.
RenderScript is a JSON-based format for describing videos from start to finish. You can think of it as HTML for creating videos and images.
Creatomate allows you to edit RenderScript within its interactive video editor – just drag and drop a design into place and see its RenderScript in real time. This makes it easy to start with, without having to know every detail.

---
url: "https://creatomate.com/docs/account/how-are-credits-calculated"
title: "How are credits calculated? - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

Account

# How are credits calculated?

Videos and images require processing capacity to produce. The amount needed depends on many factors, with the most significant being export resolution and video length. To make these costs predictable, Creatomate uses a unit called "API credits," which is based on the processing power required to generate a video or image.

The credit amount for a template is displayed under _Single Export_ in the template editor. You can also view used credits under _API Log_ in your dashboard.

We recommend the Growth tier (10,000 credits) for most new users. This plan includes approximately 12 hours of 720p video production (1280 × 720 at 25 fps), plus access to the [Preview SDK](https://creatomate.com/docs/api/preview-sdk/what-is-the-preview-sdk) and team collaboration features. You can scale your credits up or down at any time.

## Credits per render

An image always costs 1 credit, regardless of resolution. To calculate the number of credits for a video, use the following formula (rounded up to at least 1 credit per video):

![](https://creatomate.com/assets/docs/account/how-are-credits-calculated/credits-formula.svg)

The following parameters are used in this formula:

- Width: The width of the video in pixels
- Height: The height of the video in pixels
- FPS: The frame rate of the video
- Duration: The length of the video in seconds

Put another way, 1 credit equals 100 million pixels.

## Number of video minutes

Using the same logic, you can calculate the number of video minutes by rewriting the formula. For example, if your average video is exported at 720p resolution (1280 by 720) with a frame rate of 25, then 10,000 credits provide the following amount of video:

![](https://creatomate.com/assets/docs/account/how-are-credits-calculated/video-minutes-formula.svg)

This means the "Growth 10K" plan provides approximately 12 hours of video output.

## Transcription costs

Creatomate can auto-generate subtitles based on the clips included in your video. This process is known as automatic transcription or speech-to-text.

Transcription is provided at no charge for high and medium resolution videos. Transcription costs (at a rate of 10 credits per minute) are only applied when they exceed the rendering credit costs. This means subtitles are free for any video at 720p resolution and above.

## Related resources

- [How does the pricing work?](https://creatomate.com/docs/account/how-does-the-pricing-work)
- [Limits and concurrency](https://creatomate.com/docs/api/reference/limits-and-concurrency)
- [Where can I find my invoices?](https://creatomate.com/docs/account/where-can-i-find-my-invoices)
- [How can I cancel my plan?](https://creatomate.com/docs/account/how-can-i-cancel-my-plan)
---
url: "https://creatomate.com/docs/api/quick-start/concatenate-multiple-videos"
title: "Concatenate multiple videos - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

API & Integration -> Quick Start

# Concatenate multiple videos

This example shows how to combine multiple videos into one using RenderScript.

## Step 1    Declare two videos

Declare two video elements. Make sure that they are on the same track to have them play after one another.

Open in editor

JSONcURLNode.jsPHPRubyPythonC#GoJava

```
curl -X POST https://api.creatomate.com/v2/renders \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer YOUR_API_KEY_HERE" \
     -d '{
  "output_format": "mp4",
  "width": 1920,
  "height": 1080,
  "elements": [\
    {\
      "type": "video",\
      "source": "https://cdn.creatomate.com…/demo/video1.mp4",\
      "track": 1\
    },\
    {\
      "type": "video",\
      "source": "https://cdn.creatomate.com…/demo/video2.mp4",\
      "track": 1\
    }\
  ]
}'
```

## Step 2    Add an optional transition

To apply a transition effect between the videos, add an animation to the second video, with

```
transition
```

set to

```
true
```

.

Open in editor

JSONcURLNode.jsPHPRubyPythonC#GoJava

```
curl -X POST https://api.creatomate.com/v2/renders \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer YOUR_API_KEY_HERE" \
     -d '{
  "output_format": "mp4",
  "width": 1920,
  "height": 1080,
  "elements": [\
    {\
      "type": "video",\
      "source": "https://cdn.creatomate.com…/demo/video1.mp4",\
      "track": 1\
    },\
    {\
      "type": "video",\
      "source": "https://cdn.creatomate.com…/demo/video2.mp4",\
      "track": 1,\
      "animations": [\
        {\
          "duration": 1,\
          "transition": true,\
          "type": "fade"\
        }\
      ]\
    }\
  ]
}'
```

## Related resources

- [The timeline](https://creatomate.com/docs/api-integration/render-script/the-timeline)
- [Synchronize multiple elements](https://creatomate.com/docs/api-integration/quick-start/synchronize-multiple-elements)
- [Video properties in RenderScript](https://creatomate.com/docs/api-integration/render-script/video-element)
- [Create a video by RenderScript](https://creatomate.com/docs/api-integration/quick-start/create-a-video-by-render-script)
---
url: "https://creatomate.com/docs/api/quick-start/distribute-elements-over-time"
title: "Distribute elements over time - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

API & Integration -> Quick Start

# Distribute elements over time

This example shows how to evenly distribute a series of elements across the [timeline](https://creatomate.com/docs/api/render-script/the-timeline) using RenderScript.

## Step 1    Start with the main content

As a starting point, we'll start with an audio element that acts as our main content. We'll use a music file with a length of exactly 22 seconds.The goal is to add a series of background images evenly spaced across the music.

Open in editor

JSONcURLNode.jsPHPRubyPythonC#GoJava

```
curl -X POST https://api.creatomate.com/v2/renders \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer YOUR_API_KEY_HERE" \
     -d '{
  "output_format": "mp4",
  "width": 1280,
  "height": 720,
  "elements": [\
    {\
      "type": "audio",\
      "source": "https://cdn.creatomate.com…/demo/music1.mp3"\
    }\
  ]
}'
```

## Step 2    Add the background images

Next, we'll add the images. Because we want to play these images in sequence, they are placed on the same track (track 1). To make the elements distribute equally over the track, we use a fractional duration.Setting the duration to

```
1 fr
```

means that each element takes an equal portion relative to other elements on the same track. In other words, because there are 3 images, and each element takes up 1 fraction, each image occupies 1/3 of the track's total length.

Open in editor

JSONcURLNode.jsPHPRubyPythonC#GoJava

```
curl -X POST https://api.creatomate.com/v2/renders \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer YOUR_API_KEY_HERE" \
     -d '{
  "output_format": "mp4",
  "width": 1280,
  "height": 720,
  "elements": [\
    {\
      "type": "audio",\
      "source": "https://cdn.creatomate.com…/demo/music1.mp3"\
    },\
    {\
      "type": "image",\
      "track": 1,\
      "duration": "1 fr",\
      "source": "https://cdn.creatomate.com…/demo/image1.jpg"\
    },\
    {\
      "type": "image",\
      "track": 1,\
      "duration": "1 fr",\
      "source": "https://cdn.creatomate.com…/demo/image2.jpg"\
    },\
    {\
      "type": "image",\
      "track": 1,\
      "duration": "1 fr",\
      "source": "https://cdn.creatomate.com…/demo/image3.jpg"\
    }\
  ]
}'
```

## Step 3    Enable looping for video elements

The same concepts apply when using video elements, but make sure they're set to loop – otherwise, the video may not be able to run for its specified duration.You can observe the loop in action in each clip; each file lasts only three seconds, so the videos are repeated to cover their fractional duration.

Open in editor

JSONcURLNode.jsPHPRubyPythonC#GoJava

```
curl -X POST https://api.creatomate.com/v2/renders \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer YOUR_API_KEY_HERE" \
     -d '{
  "output_format": "mp4",
  "width": 1280,
  "height": 720,
  "elements": [\
    {\
      "type": "audio",\
      "source": "https://cdn.creatomate.com…/demo/music1.mp3"\
    },\
    {\
      "type": "video",\
      "track": 1,\
      "duration": "1 fr",\
      "loop": true,\
      "source": "https://cdn.creatomate.com…/demo/video1.mp4"\
    },\
    {\
      "type": "video",\
      "track": 1,\
      "duration": "1 fr",\
      "loop": true,\
      "source": "https://cdn.creatomate.com…/demo/video2.mp4"\
    },\
    {\
      "type": "video",\
      "track": 1,\
      "duration": "1 fr",\
      "loop": true,\
      "source": "https://cdn.creatomate.com…/demo/video3.mp4"\
    }\
  ]
}'
```

## Related resources

- [The timeline](https://creatomate.com/docs/api/render-script/the-timeline)
- [Synchronize multiple elements](https://creatomate.com/docs/api/quick-start/synchronize-multiple-elements)
- [Auto arrangement](https://creatomate.com/docs/fundamentals/template-editor/auto-arrangement)
- [Group elements into scenes](https://creatomate.com/docs/api/quick-start/group-elements-into-scenes)
---
url: "https://creatomate.com/docs/api/quick-start/introduction"
title: "Integrate with Creatomate's API - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

API & Integration -> Quick Start

# Integrate with Creatomate's API

You can integrate with the Creatomate API in just minutes, whether you're working directly with the API, using a no-code platform, or embedding video previews in your application.

[**API Quick Start** \\
\\
To create a video or image only takes a single API request. This code-based example shows how to get started quickly.](https://creatomate.com/docs/api/quick-start/create-a-video-by-template) [**REST API Reference** \\
\\
Complete technical documentation for Creatomate's REST API, including authentication, endpoints, and request formats.](https://creatomate.com/docs/api/reference/introduction) [**No-code Integration** \\
\\
Integrate with Creatomate through Zapier, Make.com, Pabbly, or Bubble.io.](https://creatomate.com/docs/api/quick-start/no-code-integration) [**Preview SDK** \\
\\
The Preview SDK brings video rendering to the browser. This is for when you'd like to build your own video editing applications.](https://creatomate.com/docs/api/preview-sdk/what-is-the-preview-sdk)

## Related resources

- [Template modifications](https://creatomate.com/docs/fundamentals/getting-started/template-modifications)
- [Automating a Template](https://creatomate.com/docs/fundamentals/getting-started/automating-a-template)
- [What is a template?](https://creatomate.com/docs/fundamentals/getting-started/what-is-a-template)
- [Minimum requirements of the Preview SDK](https://creatomate.com/docs/api/preview-sdk/minimum-requirements)
---
url: "https://creatomate.com/docs/api/quick-start/no-code-integration"
title: "No-code integration - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

API & Integration -> Quick Start

# No-code integration

Creatomate is officially supported by Zapier and Make.com, both very popular platforms to set up automation workflows without using code.

Each of the platform have their own merits and different app integrations. If you are not yet bound to a specific no-code platform, we recommend starting with Zapier as it provides the easiest way to get started.

[**Integrate using Zapier** \\
\\
Read how to set up a Zap workflow that integrates Creatomate.](https://creatomate.com/docs/tutorials/zapier) [**Integrate with Make.com** \\
\\
How to integrate with Make.com, formerly known as Integromat.](https://creatomate.com/docs/tutorials/make) [**Integrate using n8n** \\
\\
Integrate using n8n; a popular low-code automation platform.](https://creatomate.com/docs/tutorials/n8n) [**Using a different platform** \\
\\
Creatomate's API can be invoked using a simple HTTP request.](https://creatomate.com/docs/api/quick-start/create-a-video-by-template)

## Related resources

- [REST API](https://creatomate.com/docs/api/reference/introduction)
- [What is a template?](https://creatomate.com/docs/fundamentals/getting-started/what-is-a-template)
- [Automating a Template](https://creatomate.com/docs/fundamentals/getting-started/automating-a-template)
- [Welcome to Creatomate](https://creatomate.com/docs/fundamentals/getting-started/introduction)
---
url: "https://creatomate.com/docs/api/reference/create-a-render"
title: "Create a Render - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

API & Integration -> API Reference

# Create a Render

This API endpoint allows you to create a video, image, or GIF, which is also referred to as a [Render](https://creatomate.com/docs/api/reference/what-is-a-render).

## Parameters

template\_idstringoptional

The ID of the template created in the editor. If you don't want to use a template, you can omit this parameter and provide [RenderScript](https://creatomate.com/docs/api/quick-start/create-a-video-by-render-script) directly in the API request.

modificationsstringoptional

Changes to apply to the template before it is rendered. Learn more about modifications [on this page](https://creatomate.com/docs/fundamentals/getting-started/template-modifications).

render\_scalenumberoptional

The scale at which to render. The default value is 1.0 (100%), which means the output is generated at original resolution. Can be a number between 0.1 and 10.

max\_widthnumberoptional

Scales the output so that its width never exceeds the provided number. This parameter can be combined with `max_height`. If set, `render_scale` is ignored.

max\_heightnumberoptional

Scales the output so that its height never exceeds the provided number. This parameter can be combined with `max_width`. If set, `render_scale` is ignored.

webhook\_urlnumberoptional

A URL that is called when the render succeeds or fails.

metadatastringoptional

A value you want to pass to the webhook URL.

JSONcURLNode.jsPHPRubyPythonC#GoJava

```
curl -X POST https://api.creatomate.com/v2/renders \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer YOUR_API_KEY_HERE" \
     -d '{
  "template_id": "YOUR_TEMPLATE_ID_HERE",
  "modifications": {
    "Text-1": "This text is placed in the element Text-1",
    "Video-1": "https://cdn.creatomate.com…/demo/video1.mp4"
  },
  "render_scale": 0.75,
  "max_width": 1080,
  "max_height": 1080,
  "webhook_url": "https://example.com…/webhook",
  "metadata": "Any text value"
}'
```

## Examples

See the examples below to get started using this API endpoint.

[**Template-based Rendering** \\
\\
This example shows how to generate a video based on a template.](https://creatomate.com/docs/api/quick-start/create-a-video-by-template) [**Using RenderScript** \\
\\
If you prefer not to use a template, you can pass the RenderScript data directly.](https://creatomate.com/docs/api/quick-start/create-a-video-by-render-script)

## Related resources

- [What is a Render?](https://creatomate.com/docs/api/reference/what-is-a-render)
- [Template modifications](https://creatomate.com/docs/fundamentals/getting-started/template-modifications)
- [Set up a webhook](https://creatomate.com/docs/api/reference/set-up-a-webhook)
- [Get the status of a Render](https://creatomate.com/docs/api/reference/get-the-status-of-a-render)
---
url: "https://creatomate.com/docs/api/render-script/audio-element"
title: "Audio properties in RenderScript - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

API & Integration -> RenderScript

# Audio properties in RenderScript

These properties extend the base [element properties](https://creatomate.com/docs/api/render-script/element-properties).

### Duration

Duration in seconds, or 'media' to match the source audio's full length.

#### Example

`"duration": "media",`

#### Default

`"duration": "media",`

### Source

URL or GUID of the audio file. When using AI generation (via 'provider' property), this becomes the text prompt for audio generation.

#### Example

`"source": "https://...",`

#### Default

`"source": null,`

### Provider

Enables AI audio generation using specified provider and model (such as ElevenLabs or OpenAI). When set, the 'source' value is used as the generation prompt. Use the template editor to understand how the provider is formatted.

#### Example

`"provider": "elevenlabs ...",
"source": "A soothing voice narration"`

#### Default

`"provider": null,`

### Audio trimming

Extract a portion of the source audio. 'trim\_start' sets the starting point (seconds), 'trim\_duration' limits the extracted length (seconds). Both work together to define the clip boundaries.

#### Example

`"trim_start": 5,
"trim_duration": 10,`

#### Defaults

`"trim_start": null,
"trim_duration": null,`

### Loop

Repeats the audio continuously when it ends. Cannot be used with trim\_start or trim\_duration properties.

#### Example

`"loop": true,`

#### Default

`"loop": false,`

### Volume

Audio volume level from 0% (muted) to 100% (original volume).

#### Example

`"volume": "50%",`

#### Default

`"volume": "100%",`

### Audio fading

Gradual volume transitions at audio boundaries. 'audio\_fade\_in' creates a fade from silence over the specified duration (seconds) at the start, 'audio\_fade\_out' fades to silence at the end.

#### Example

`"audio_fade_in": 2,
"audio_fade_out": 2,`

#### Defaults

`"audio_fade_in": null,
"audio_fade_out": null,`

## Related resources

- [The Timeline in RenderScript](https://creatomate.com/docs/api/render-script/the-timeline)
- [Element properties in RenderScript](https://creatomate.com/docs/api/render-script/element-properties)
- [The JSON structure of RenderScript](https://creatomate.com/docs/api/render-script/json-structure)
- [Create a video by RenderScript](https://creatomate.com/docs/api/quick-start/create-a-video-by-render-script)
---
url: "https://creatomate.com/docs/api/render-script/element-properties"
title: "Element properties in RenderScript - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

API & Integration -> RenderScript

# Element properties in RenderScript

These universal properties are available on all RenderScript elements and control their fundamental behavior, appearance, and positioning.

Some properties may behave differently or include additional options based on element type; see the dedicated [Image](https://creatomate.com/docs/api/render-script/image-element), [Video](https://creatomate.com/docs/api/render-script/video-element), [Audio](https://creatomate.com/docs/api/render-script/audio-element), [Text](https://creatomate.com/docs/api/render-script/text-element), [Shape](https://creatomate.com/docs/api/render-script/shape-element), and [Composition](https://creatomate.com/docs/api/render-script/composition-element) element pages for specifics.

### Layer ordering

The track number on which this element is placed.

#### Example

`"track": 2,`

#### Default

`"track": null,`

### Element timing

The time at which you want the element to appear within its composition and the duration for which you would like the element to appear.

#### Example

`"time": 5.5,
"duration": 10,`

#### Defaults

`"time": null,
"duration": null,`

### Element positioning

The x-axis and y-axis position of the element in the composition.

#### Example

`"x": 250,
"y": 500,`

#### Defaults

`"x": "50%",
"y": "50%",`

### Element dimensions

The width and height of the element in relation to the composition.

#### Example

`"width": 300,
"height": 200,`

#### Defaults

`"width": "100%",
"height": "100%",`

### Aspect ratio

Use this properties in conjunction with the width and height to contraint the dimensions to a particular aspect ratio (width/height). A value of 1 is square, a value of 1.6 is 16:10.

#### Example

`"aspect_ratio": 1.6,`

#### Default

`"aspect_ratio": null,`

### Padding

Padding of the element on the horizontal and vertical axis.

#### Example

`"x_padding": "2vw",
"y_padding": "1vh",`

#### Defaults

`"x_padding": "0vw",
"y_padding": "0vh",`

### Render order

The order in which the elements are rendered. When set to null (the default), the element is rendered in the same order in which it is defined.

#### Example

`"z_index": 10,`

#### Default

`"z_index": null,`

### Transform origin

The element's origin from which its position, scale, rotate, and skew transformations are applied.

#### Example

`"x_anchor": "0%",
"y_anchor": "100%",`

#### Defaults

`"x_anchor": "50%",
"y_anchor": "50%",`

### Element scaling

The horizontal and vertical scale transformation in percent.

#### Example

`"x_scale": "150%",
"y_scale": "80%",`

#### Defaults

`"x_scale": "100%",
"y_scale": "100%",`

### Element skewing

The horizontal and vertical skew transformation in degrees.

#### Example

`"x_skew": 15,
"y_skew": -10,`

#### Defaults

`"x_skew": "0°",
"y_skew": "0°",`

### Element rotation

Rotates the element in 3D space along the x, y, and z axes. The perspective controls the 3D depth effect, and backface\_visible determines whether to show the element's back side when rotated.

#### Example

`"x_rotation": "45°",
"y_rotation": "30°",
"z_rotation": "90°",
"perspective": 1000,
"backface_visible": false,`

#### Defaults

`"x_rotation": "0°",
"y_rotation": "0°",
"z_rotation": "0°",
"perspective": null,
"backface_visible": true,`

### Element fill styling

The fill color of the element. It may be a string or an array of color stops if fill\_mode is set to linear or radial. Use the template editor to see how color stops are formatted. There are 3 fill modes: solid, linear, and radial.

#### Example

`"fill_color": "#3B82F6",
"fill_mode": "linear",
"fill_x0": "0%",
"fill_y0": "0%",
"fill_x1": "100%",
"fill_y1": "100%",
"fill_radius": "75%",`

#### Defaults

`"fill_color": null,
"fill_mode": "solid",
"fill_x0": "50%",
"fill_y0": "0%",
"fill_x1": "50%",
"fill_y1": "100%",
"fill_radius": "50%",`

### Element stroke styling

The stroke color, width, and styling of the element. There are 3 stroke cap options: butt, square, and round. There are 3 stroke join options: miter, bevel, and round.

#### Example

`"stroke_color": "#1F2937",
"stroke_width": "2vmin",
"stroke_cap": "square",
"stroke_join": "miter",
"stroke_start": "10%",
"stroke_end": "90%",
"stroke_offset": "5%",`

#### Defaults

`"stroke_color": null,
"stroke_width": "0.1vmin",
"stroke_cap": "round",
"stroke_join": "round",
"stroke_start": "0%",
"stroke_end": "100%",
"stroke_offset": "0%",`

### Border radius

The border radius of the element.

#### Example

`"border_radius": "1vmin",`

#### Default

`"border_radius": "0vmin",`

### Element shadow

The shadow color, blur, and offset of the element. Set shadow\_color to null to disable the shadow.

#### Example

`"shadow_color": "#000000",
"shadow_blur": "5vmin",
"shadow_x": "2vmin",
"shadow_y": "2vmin",`

#### Defaults

`"shadow_color": null,
"shadow_blur": "3vmin",
"shadow_x": "0vmin",
"shadow_y": "0vmin",`

### Content clipping

When set to true, the element's content is clipped to its borders.

#### Example

`"clip": true,`

#### Default

`"clip": false,`

### Element transparency

The opacity of the element.

#### Example

`"opacity": "75%",`

#### Default

`"opacity": "100%",`

### Layer blending

The blend mode of the element. These options are available: none, multiply, screen, overlay, darken, lighten, color-dodge, color-burn, hard-light, soft-light, lighter, difference, exclusion, hue, saturation, color, luminosity.

#### Example

`"blend_mode": "multiply",`

#### Default

`"blend_mode": "none",`

### Color filtering

The color filter that is applied to the element and its intensity. These options are currently available: none, brighten, contrast, hue, invert, grayscale, and sepia.

#### Example

`"color_filter": "grayscale",
"color_filter_value": "50%",`

#### Defaults

`"color_filter": "none",
"color_filter_value": "0%",`

### Color overlay

A color that is applied on top the element.

#### Example

`"color_overlay": "#ff0000",`

#### Default

`"color_overlay": null,`

### Element blur effect

The radius of the blur that is applied to the element and the algorithm used to blur the element. There are 3 blur modes: stack, box, and box-2.

#### Example

`"blur_radius": 5,
"blur_mode": "box",`

#### Defaults

`"blur_radius": 0,
"blur_mode": "stack",`

### Element masking

By setting the mask mode, the element is used as a mask for the element one track below it. The options alpha and alpha-inverted use the alpha channel of this element, and luma and luma-inverted use the luminance.

#### Example

`"mask_mode": "alpha",`

#### Default

`"mask_mode": null,`

### Pattern repeat

When set to true, the element is repeated in its composition, acting as a fill pattern.

#### Example

`"repeat": true,`

#### Default

`"repeat": false,`

### Element visibility and interaction

Controls whether the element is rendered and if users can interact with it in the template designer. When visible is set to false, the element is not rendered. By setting locked to false, the user is not able to interact with the element in the template designer.

#### Example

`"visible": false,
"locked": true,`

#### Defaults

`"visible": true,
"locked": false,`

### Element warping

Distorts the element's shape using a grid of control points. Use 'default' mode for flexible grid-based warping, or 'perspective' mode for four-corner distortion similar to perspective correction.

#### Example

`"warp_mode": "perspective",
"warp_matrix": [\
[\
    { "x": "32", "y": "4%" },\
    { "x": "84%", "y": "19%" }\
],\
[\
    { "x": "26%", "y": "90%" },\
    { "x": "100%", "y": "83%" }\
]\
],`

#### Defaults

`"warp_mode": "default",
"warp_matrix": null`

### Animation keyframes

An array of animation keyframes. Use the template editor to see which animations are available.

#### Example

`"animations": [\
{\
    "time": 0,\
    "duration": 1,\
    "easing": "linear",\
    "type": "fade"\
}\
],`

#### Default

`"animations": null,`

## Related resources

- [The Timeline in RenderScript](https://creatomate.com/docs/api/render-script/the-timeline)
- [Top-level properties in RenderScript](https://creatomate.com/docs/api/render-script/top-level-properties)
- [The JSON structure of RenderScript](https://creatomate.com/docs/api/render-script/json-structure)
- [Create a video by RenderScript](https://creatomate.com/docs/api/quick-start/create-a-video-by-render-script)
---
url: "https://creatomate.com/docs/api/render-script/the-timeline"
title: "The timeline - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

API & Integration -> RenderScript

# The Timeline in RenderScript

The timeline determines when elements appear in your video. This only applies to MP4 and GIF files – the timeline does not apply when creating JPEG or PNG images.

Each element has its place on the timeline. There are three attributes that define this placement: `time`, `duration`, and `track`. You can omit any of these attributes; in that case, Creatomate will assign these values automatically.

## Time and duration

The `time` and `duration` properties let you specify exactly when an element appears in your video. In the example below, a text element appears at the 2-second mark and remains visible for 4 seconds:

JSON

```
{
  "output_format": "mp4",
  "width": 1920,
  "height": 1080,
  "elements": [\
    {\
      "type": "text",\
      "time": 2,\
      "duration": 4,\
      "text": "This element is shown in the video from 00:02 to 00:06."\
    }\
  ]
}
```

When you don't specify a time or duration, these values are calculated automatically. For instance, if you have a 5-second input video and want your output video to adapt to this length, you can simply omit the duration parameter:

JSON

```
{
  "output_format": "mp4",
  "width": 1920,
  "height": 1080,
  "elements": [\
    {\
      "type": "video",\
      "source": "https://cdn.creatomate.com…/demo/5-second-video.mp4"\
    }\
  ]
}
```

For more information about auto-arrangement, see [the template editor](https://creatomate.com/docs/fundamentals/template-editor/auto-arrangement) documentation.

## Tracks

Tracks allow you to arrange elements to play in sequence. When multiple elements share the same track number, they play one after another.

In this example, both videos share the same track, causing the second video to begin immediately after the first one finishes:

JSON

```
{
  "output_format": "mp4",
  "width": 1920,
  "height": 1080,
  "elements": [\
    {\
      "name": "Video-1",\
      "type": "video",\
      "track": 1,\
      "source": "https://cdn.creatomate.com…/demo/video1.mp4"\
    },\
    {\
      "name": "Video-2",\
      "type": "video",\
      "track": 1,\
      "source": "https://cdn.creatomate.com…/demo/video2.mp4"\
    }\
  ]
}
```

![](https://creatomate.com/assets/docs/api/render-script/the-timeline/same-track.png)

Let's expand this example by adding a text element without specifying a track number. In this case, RenderScript automatically assigns this element to its own unique track:

JSON

```
{
  "output_format": "mp4",
  "width": 1920,
  "height": 1080,
  "elements": [\
    {\
      "name": "Video-1",\
      "type": "video",\
      "track": 1,\
      "source": "https://cdn.creatomate.com…/demo/video1.mp4"\
    },\
    {\
      "name": "Video-2",\
      "type": "video",\
      "track": 1,\
      "source": "https://cdn.creatomate.com…/demo/video2.mp4"\
    },\
    {\
      "name": "New-Text-Element",\
      "type": "text",\
      "text": "This text element is assigned its own track."\
    }\
  ]
}
```

![](https://creatomate.com/assets/docs/api/render-script/the-timeline/unassigned-track.png)

Notice how the text element is automatically positioned on track 2. In this arrangement, the duration of track 2 adapts to match track 1, which in turn spans the combined length of both video elements.

## Compositions

Compositions help you organize your timeline by creating self-contained groups of elements. Each composition has its own set of tracks, allowing you to build modular segments in your project.

A practical example is pairing voice-over audio with a background image. Using a composition, you can make sure the image remains visible for exactly as long as the audio plays, without having to manually provide their timing:

JSON

```
{
  "output_format": "mp4",
  "width": 1920,
  "height": 1080,
  "elements": [\
    {\
      "name": "Scene-1-Composition",\
      "type": "composition",\
      "track": 1,\
      "elements": [\
        {\
          "name": "Scene-1-Voiceover",\
          "type": "audio"\
        },\
        {\
          "name": "Scene-1-Picture",\
          "type": "image"\
        }\
      ]\
    },\
    {\
      "name": "Scene-2-Composition",\
      "type": "composition",\
      "track": 1,\
      "elements": [\
        {\
          "name": "Scene-2-Voiceover",\
          "type": "audio"\
        },\
        {\
          "name": "Scene-2-Picture",\
          "type": "image"\
        }\
      ]\
    }\
  ]
}
```

![](https://creatomate.com/assets/docs/api/render-script/the-timeline/compositions.png)

An important aspect of video automation is handling varying input lengths. As shown in the previous examples, RenderScript enables you to create a timeline that automatically adjusts based on its content. See these pages to learn more:

[**Synchronize multiple elements** \\
\\
Setting the duration of one element based on another element.](https://creatomate.com/docs/api/quick-start/synchronize-multiple-elements) [**Group elements into scenes** \\
\\
Organize the timeline by grouping elements into scenes.](https://creatomate.com/docs/api/quick-start/group-elements-into-scenes)

## Related resources

- [The JSON structure of RenderScript](https://creatomate.com/docs/api/render-script/json-structure)
- [Element properties](https://creatomate.com/docs/api/render-script/element-properties)
- [Create a video by RenderScript](https://creatomate.com/docs/api/quick-start/create-a-video-by-render-script)
- [Distribute elements over time](https://creatomate.com/docs/api/quick-start/distribute-elements-over-time)
---
url: "https://creatomate.com/docs/api/render-script/video-element"
title: "Video properties in RenderScript - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

API & Integration -> RenderScript

# Video properties in RenderScript

These properties extend the base [element properties](https://creatomate.com/docs/api/render-script/element-properties).

### Duration

Duration in seconds, or 'media' to match the source video's full length.

#### Example

`"duration": "media",`

#### Default

`"duration": "media",`

### Source

URL or GUID of the video file. When using AI generation (via 'provider' property), this becomes the text prompt for video generation.

#### Example

`"source": "https://...",`

#### Default

`"source": null,`

### Provider

Enables AI video generation using specified provider and model. When set, the 'source' value is used as the generation prompt. Use the template editor to understand how the provider is formatted.

#### Example

`"provider": "stabilityai ...",
"source": "A beautiful sunset"`

#### Default

`"provider": null,`

### Fit

Controls how the video is resized within the element bounds: 'cover' (fills area, may crop), 'contain' (fits entirely, may letterbox), or 'fill' (stretches to fill).

#### Example

`"fit": "contain",`

#### Default

`"fit": "cover",`

### Video trimming

Extract a portion of the source video. 'trim\_start' sets the starting point (seconds), 'trim\_duration' limits the extracted length (seconds). Both work together to define the clip boundaries.

#### Example

`"trim_start": 5,
"trim_duration": 10,`

#### Defaults

`"trim_start": null,
"trim_duration": null,`

### Loop

Repeats the video continuously when it ends. Cannot be used with trim\_start or trim\_duration properties.

#### Example

`"loop": true,`

#### Default

`"loop": false,`

### Volume

Audio volume level from 0% (muted) to 100% (original volume).

#### Example

`"volume": "50%",`

#### Default

`"volume": "100%",`

### Audio fading

Gradual volume transitions at video boundaries. 'audio\_fade\_in' creates a fade from silence over the specified duration (seconds) at the start, 'audio\_fade\_out' fades to silence at the end.

#### Example

`"audio_fade_in": 2,
"audio_fade_out": 2,`

#### Defaults

`"audio_fade_in": null,
"audio_fade_out": null,`

## Related resources

- [The Timeline in RenderScript](https://creatomate.com/docs/api/render-script/the-timeline)
- [Element properties in RenderScript](https://creatomate.com/docs/api/render-script/element-properties)
- [The JSON structure of RenderScript](https://creatomate.com/docs/api/render-script/json-structure)
- [Create a video by RenderScript](https://creatomate.com/docs/api/quick-start/create-a-video-by-render-script)
---
url: "https://creatomate.com/docs/fundamentals/getting-started/automating-a-template"
title: "Automating a Template - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

Fundamentals -> Getting Started

# Automating a Template

Once you have set up a [template](https://creatomate.com/docs/fundamentals/getting-started/what-is-a-template), you can start automating it. There are [several methods](https://creatomate.com/docs/fundamentals/getting-started/introduction) available to do so.

Every automation method follows the same concept: a template serves as the foundation for generating a video or image file. When generating a new file, Creatomate creates a copy of your template and applies the modifications you specify in your spreadsheet or API request. You can edit any attribute of a template, such as text values, images, footage, or colors. The template is then rendered into a video or image file.

## Modifications

A template consists of building blocks called "elements". These include texts, images, video clips, and shapes that together make up the video from beginning to end. Each element has its own properties that define its position on the canvas, time placement, and styles.

Any of these properties can be targeted using a concept called "modifications". This is a data format that describes the changes to be made to the template. If you're using [batch generation with a spreadsheet](https://creatomate.com/blog/how-to-create-many-videos-in-bulk-using-a-spreadsheet), you won't need to interact directly with this format as it's handled in the background. If you're using Zapier, Make.com, or creating your own API integration, refer to the following page to learn more:

[**Modifications format** \\
\\
Learn how to apply changes to a template using modifications.](https://creatomate.com/docs/fundamentals/getting-started/template-modifications)

## Dynamic properties

In Creatomate, a template property (e.g. `text`, `font_size`, or `fill_color`) that is meant to be replaced is referred to as a dynamic property. This is merely indicative; in fact, any property can be changed through the API regardless of whether it's marked as dynamic.

However, this distinction matters when using Creatomate's no-code integrations – only the template's dynamic properties will appear as input fields in the spreadsheet, form, Zapier, or Make.com automation methods.

To make an element property dynamic, open the template in the editor and locate the property in the right-hand panel. When hovering over the property, you'll see an icon that indicates whether the element is marked as dynamic. Clicking this icon toggles the dynamic status.

![](https://creatomate.com/assets/docs/fundamentals/getting-started/automating-a-template/dynamic-property.png)

Even when using the API integration, it's still recommended to mark the intended properties as dynamic. This clearly indicates which properties are meant to be replaceable values, and the API instructions under the 'Use Template' button will show examples based on the template's dynamic properties.

## Related resources

- [Template modifications](https://creatomate.com/docs/fundamentals/getting-started/template-modifications)
- [Create a video by template](https://creatomate.com/docs/api/quick-start/create-a-video-by-template)
- [No-code integration](https://creatomate.com/docs/api/quick-start/no-code-integration)
- [What is RenderScript?](https://creatomate.com/docs/fundamentals/getting-started/what-is-render-script)
---
url: "https://creatomate.com/docs/fundamentals/getting-started/introduction"
title: "Welcome to Creatomate - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

Fundamentals -> Getting Started

# Welcome to Creatomate

Creatomate is a platform for creating videos and images through automation. Most people use it for social media, marketing, and video automation.

You don't need to be technical to get started. The platform offers multiple approaches, from simple spreadsheet-based workflows to advanced API integrations, so you can choose what works best for your skills and needs.

## Option 1: Simple automation

The easiest way to get started with automation is by using a spreadsheet.

For example, you might:

- Generate 100 videos from 100 spreadsheet rows using a single design template
- Create social media visuals for an entire month in advance, all at once
- Automate the production of personalized videos for thousands of customers

[**Automate Videos using a Spreadsheet** \\
\\
This step-by-step tutorial shows how to get started with video automation using a spreadsheet.](https://creatomate.com/blog/how-to-create-many-videos-in-bulk-using-a-spreadsheet) [**Automate Images using a Spreadsheet** \\
\\
The same principles apply to image automation, using a slightly different template.](https://creatomate.com/blog/how-to-create-many-images-in-bulk-using-a-spreadsheet)

## Option 2: Integrate with Creatomate's API

Creatomate is built with a strong focus on developers and API integration. This allows you to create any type of video or image using a REST API.

For example, you might:

- Use your preferred programming language (Python, JavaScript, etc.) to create videos
- Add video or image generation capabilities to an existing application
- Build a SaaS or service that leverages Creatomate's features

[**API Quick Start Example** \\
\\
This quick start example shows how to make a single API request to generate a video through code.](https://creatomate.com/docs/api/quick-start/create-a-video-by-template) [**Building a Full-Stack Solution** \\
\\
In addition to the API, Creatomate provides a front-end SDK that extends its browser-based tools.](https://creatomate.com/docs/api/preview-sdk/what-is-the-preview-sdk)

## Option 3: Using no-code automation

Built on top of the API, Creatomate is officially supported by popular no-code platforms including Zapier and Make.com.

For example, you might:

- Build automations using a visual, drag-and-drop interface without coding
- Set up automated workflows using any combination of over 8,000 supported apps
- Generate daily AI-powered videos that automatically post to social media

[**Integrate using Zapier** \\
\\
Zapier is a beginner-friendly platform for getting started with no-code automation.](https://creatomate.com/docs/tutorials/zapier) [**Integrate with Make.com** \\
\\
Make.com is better suited for advanced automation workflows.](https://creatomate.com/docs/tutorials/make) [**Integrate using n8n** \\
\\
While not strictly a no-code platform, n8n.io offers a good balance between no-code solutions and custom development.](https://creatomate.com/docs/tutorials/n8n)

## Related resources

- [What is a template?](https://creatomate.com/docs/fundamentals/getting-started/what-is-a-template)
- [Automating a Template](https://creatomate.com/docs/fundamentals/getting-started/automating-a-template)
- [Integrate with Creatomate's API](https://creatomate.com/docs/api/quick-start/introduction)
- [No-code integration](https://creatomate.com/docs/api/quick-start/no-code-integration)
---
url: "https://creatomate.com/docs/fundamentals/getting-started/template-modifications"
title: "Template modifications - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

Fundamentals -> Getting Started

# Template modifications

Template modifications only apply when integrating with the API. If you're using spreadsheet automation, [refer to this article](https://creatomate.com/blog/how-to-create-many-videos-in-bulk-using-a-spreadsheet) instead.

After completing your template in the editor, you're ready to automate it by replacing the placeholder with actual data. This is done using "modifications"; instructions that specify which changes to apply to your template before generating the final video or image.

Modifications are structured as a key-value object, where the key refers to the [RenderScript](https://creatomate.com/docs/fundamentals/getting-started/what-is-render-script) property you want to replace, and the value is what you want to replace it with. This approach allows you to edit any attribute within the template without working directly with RenderScript – maintaining separation between design and automation.

## Replacing a property

If your template has a text element named `Main-Title` and you want to change the color of the text, you can do so using the modification "`Main-Title.fill_color`". This combines the element name (`Main-Title`) with the property name (`fill_color`), connected by a dot.

You can also omit the property name and simply refer to `Main-Title`. This defaults to using the element's main property. For text elements, the main property is `text`, and for elements that expect a file, the main property is `source` (pointing to a URL):

JSON

```
{
  "Main-Title.fill_color": "#ff0000",
  "Main-Title.text": "This is the replacement text for the Main-Title element",
  "Main-Title": "This simplified syntax achieves the same result as the line above",
  "Background-Image": "https://cdn.creatomate.com…/demo/image1.jpg"
}
```

## Changing template settings

You can also modify template-level properties that aren't associated with specific elements. For example, to override the template's default dimensions, you can specify new width and height values:

JSON

```
{
  "width": 1920,
  "height": 1080
}
```

## Available properties

You can mark specific properties as "dynamic" in the template editor, signifying that the property is meant to be replaced. This isn't a requirement, but helps you organize your template by indicating which parts are placeholders.

![](https://creatomate.com/assets/docs/fundamentals/getting-started/template-modifications/dynamic-property.png)

To make a property dynamic, hover over any property in the template editor and click the icon next to the property (highlighted in red above). Once marked as dynamic, Creatomate suggests the corresponding modifications when you click the top-right "Use Template" button, and then "API Integration".

## API examples

Modifications are a powerful feature that go much further than simply replacing properties – they enable you to insert, delete, and even dynamically add new video scenes. The API documentation provides examples of how to make complex edits to a template.

[**Basic Examples** \\
\\
See how to generate a video based on a template and modifications.](https://creatomate.com/docs/api/quick-start/create-a-video-by-template) [**Editing Scenes in a Template** \\
\\
This example shows how to organize a template to include dynamic scenes.](https://creatomate.com/docs/api/quick-start/rearrange-scenes-in-a-template)

## Related resources

- [Create a video by template](https://creatomate.com/docs/api/quick-start/create-a-video-by-template)
- [What is RenderScript?](https://creatomate.com/docs/fundamentals/getting-started/what-is-render-script)
- [Rearrange scenes in a template](https://creatomate.com/docs/api/quick-start/rearrange-scenes-in-a-template)
- [Inject RenderScript into a template](https://creatomate.com/docs/api/quick-start/inject-render-script-into-a-template)
---
url: "https://creatomate.com/docs/fundamentals/getting-started/what-is-a-template"
title: "What is a template? - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

Fundamentals -> Getting Started

# What is a template?

A template is a design created in the [template editor](https://creatomate.com/docs/fundamentals/template-editor/the-timeline). It's the base for automating videos or images. A template can have placeholder elements that get replaced during automation.

A placeholder can be a text value, image, video, or any other template element. For example, the following template has a placeholder called {{name}}.

Consequently, the template can be used inside an automation workflow that replaces the placeholder with an actual name.

Just like overwriting the content of a template, it is also possible to edit the template styles, such as colors, fonts, animations, and even change the entire layout of the template during automation. This can be useful in case you have a single template, which you want to use with multiple customer using different branding.

For many use cases, using a template is the easiest way to generate videos and images. However, some use cases may require advanced automation [that go further](https://creatomate.com/docs/fundamentals/getting-started/template-modifications) than simply replacing a value in the template.

## Related resources

- [Automating a Template](https://creatomate.com/docs/fundamentals/getting-started/automating-a-template)
- [Template modifications](https://creatomate.com/docs/fundamentals/getting-started/template-modifications)
- [Editing RenderScript](https://creatomate.com/docs/fundamentals/template-editor/editing-render-script)
- [Create a video by template](https://creatomate.com/docs/api/quick-start/create-a-video-by-template)
---
url: "https://creatomate.com/docs/fundamentals/getting-started/what-is-render-script"
title: "What is RenderScript? - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

Fundamentals -> Getting Started

# What is RenderScript?

RenderScript is a technical concept and is not recommended for new users.

Most common operations can be performed entirely [using a template](https://creatomate.com/docs/fundamentals/getting-started/automating-a-template).

RenderScript is the underlying data format of Creatomate. It's a file format based on JSON. Similar to how HTML is the source code of a web page, is RenderScript the source code for a video or image. It describes the multimedia file in its entirety. Based on RenderScript, Creatomate is able to produce a visual in a process called "rendering".

With RenderScript, you're not limited to template-based automation. You can generate videos or images entirely from code, giving you full control over the visual output. This makes it ideal for creating highly dynamic content.

In most cases, you only need a basic understanding of RenderScript, as the template editor generates it automatically. This allows you to focus on design rather than code. Only when you require advanced control over a template could you consider working directly with RenderScript.

[**Create a video by RenderScript** \\
\\
Refer to this quick start example to see how RenderScript can be used with the API.](https://creatomate.com/docs/api/quick-start/create-a-video-by-render-script) [**RenderScript JSON format** \\
\\
Visit the RenderScript documentation to learn how the format works.](https://creatomate.com/docs/api/render-script/json-structure)

## Related resources

- [Editing RenderScript](https://creatomate.com/docs/fundamentals/template-editor/editing-render-script)
- [Inject RenderScript into a template](https://creatomate.com/docs/api/quick-start/inject-render-script-into-a-template)
- [Get all templates in a project](https://creatomate.com/docs/api/reference/get-all-templates-in-a-project)
- [Get a template by its ID](https://creatomate.com/docs/api/reference/get-a-template-by-its-id)
---
url: "https://creatomate.com/docs/fundamentals/template-editor/auto-arrangement"
title: "Auto arrangement - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

Fundamentals -> Template Editor

# Auto arrangement

When automating video production, you'll often need to handle elements whose length you can't predict beforehand. This includes user-uploaded videos or AI-generated speech that varies in duration yet determines how long your final video will be. You may also create designs that showcase [different numbers of images or scenes](https://creatomate.com/docs/api/quick-start/rearrange-scenes-in-a-template) with each generated video.

Auto arrangement addresses this need by enabling templates to intelligently adjust their length based on whatever materials are provided during rendering.

## Responsive by design

Every element added to your template has a responsive duration by default. When you don't explicitly set a fixed time or duration, elements are automatically positioned on the timeline in the most logical way:

- Media elements like videos or audio derive their duration from their source, whether that's an input MP4 file or the playtime of voice-over text.
- Compositions (groups of elements sharing the same timeline) automatically expand to precisely contain all their nested elements.
- Static elements like text or images don't have an inherent duration, so they occupy whatever time is available to them on the timeline.

## Understanding timeline responsiveness

Let's illustrate timeline responsiveness with an example. Imagine you want to overlay a logo on a video. How this would look is illustrated below.

In this composition, you wouldn't want to specify a fixed duration because it entirely depends on the video file provided to `Background-Video`. Therefore, you'll let Creatomate determine the time arrangement automatically. To achieve this, leave all durations at their defaults: "Media" for `Background-Video``(1)`, and "Auto" for both the `Logo``(2)` and the template composition `(3)` itself.

![](https://creatomate.com/assets/docs/fundamentals/template-editor/auto-arrangement/auto-duration.png)

Remember that a composition calculates its length based on its content. The `Logo` (being a static element) doesn't have an inherent duration, but the `Background-Video` (a media element) does. Therefore, the template will adopt the length of the background video.

By default, media elements have their duration set to "Media" to match their source length. However, in certain cases, you might want to override this by changing their duration to "Auto" instead—for example, when you need the background video to adapt to the composition's length rather than using its own duration. For more details on this approach, see [Sync Up Elements](https://creatomate.com/docs/fundamentals/template-editor/sync-up-elements).

## Automating timing

These same principles apply to an element's time position. When not specifically set, elements are positioned automatically based on the previous element in the same track.

Continuing with our example, if you have two videos that need to play sequentially, you can use both an auto-arranged timing and duration. The second video will begin exactly where the first one ends, and the total composition duration will match the combined length of both videos:

![](https://creatomate.com/assets/docs/fundamentals/template-editor/auto-arrangement/auto-time.png)

We will explore specific examples of timeline responsiveness in the following section:

[**Sync Up Elements** \\
\\
Further reading on how to synchronize multiple elements on the timeline.](https://creatomate.com/docs/fundamentals/template-editor/sync-up-elements)

## Related resources

- [The timeline](https://creatomate.com/docs/fundamentals/template-editor/the-timeline)
- [Automating a Template](https://creatomate.com/docs/fundamentals/getting-started/automating-a-template)
- [Timeline positioning](https://creatomate.com/docs/fundamentals/template-editor/timeline-positioning)
- [The foundation of RenderScript](https://creatomate.com/docs/api/render-script/json-structure)
---
url: "https://creatomate.com/docs/fundamentals/template-editor/the-timeline"
title: "The timeline - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

Fundamentals -> Template Editor

# The timeline

A video's timeline is the area where footage, audio, effects, and other media elements are arranged chronologically. It represents the duration of the video from beginning to end and consists of individual elements that are displayed over time.

Creatomate's template editor displays the timeline at the bottom of the interface. Here you can make changes by repositioning elements, managing animations and keyframes, much like any other video editing tool.

What sets Creatomate apart from other video editors is that you're not creating a one-time video. Instead, everything within Creatomate is built with automation in mind. Each component of the video you're designing can be automated in one way or another.

This automation is achieved by giving external tools access to any aspect of the template. From time placement to effects, styles, and content of elements on the timeline – all can be manipulated from an automated workflow that you fully customize. This provides complete freedom to automate any type of video according to your specific requirements.

[**Auto Arrangement** \\
\\
Learn how to set up elements so they automatically arrange on the timeline, based on their instrinsic length.](https://creatomate.com/docs/fundamentals/template-editor/auto-arrangement) [**Sync Up Elements** \\
\\
This example shows how to sync up elements so they start and end at the same time.](https://creatomate.com/docs/fundamentals/template-editor/sync-up-elements)

## Related resources

- [What is a template?](https://creatomate.com/docs/fundamentals/getting-started/what-is-a-template)
- [Automating a Template](https://creatomate.com/docs/fundamentals/getting-started/automating-a-template)
- [Timeline positioning](https://creatomate.com/docs/fundamentals/template-editor/timeline-positioning)
- [What is RenderScript?](https://creatomate.com/docs/fundamentals/getting-started/what-is-render-script)
---
url: "https://creatomate.com/docs/fundamentals/template-editor/timeline-positioning"
title: "Timeline positioning - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

Fundamentals -> Template Editor

# Timeline positioning

An element can be moved on the timeline by clicking the element while holding the mouse and dragging it the element to its new location. Similarly, the duration of an element can be changed by dragging the edges of the element.

As can be see from the example above, an element automatically snaps to a nearby element. When it does that with an element on the same track, its time is set to _Auto_, resulting the element be linked with that element. When the element is dragged over a preceding element, a transition is inserted between the two elements.

The timing of an element can also be changed by selecting the element, and looking in the right-hand panel under the Arrange properties. In the following example, you'll see both the _Start_ and _Duration_ are set to _Auto_, resulting in the values automatically being calculated.

![](https://creatomate.com/assets/docs/fundamentals/template-editor/timeline-positioning/time-and-duration-in-the-property-panel.png)

Another way to change this is by right-clicking the element in the timeline, and selecting any of the options under Auto Arrange:

![](https://creatomate.com/assets/docs/fundamentals/template-editor/timeline-positioning/time-and-duration-in-the-timeline.png)

## Related resources

- [The timeline](https://creatomate.com/docs/fundamentals/template-editor/the-timeline)
- [Auto arrangement](https://creatomate.com/docs/fundamentals/template-editor/auto-arrangement)
- [Sync up elements](https://creatomate.com/docs/fundamentals/template-editor/sync-up-elements)
- [The Timeline in RenderScript](https://creatomate.com/docs/api/render-script/the-timeline)
---
url: "https://creatomate.com/docs/tutorials/social-media"
title: "Automate Social Media Content - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

Tutorials

# Automate Social Media Content

Automatically create & post videos and images for Instagram Reels, TikTok, YouTube Shorts, Facebook, and more.

[Getting started](https://creatomate.com/docs/tutorials/getting-started) [No-code](https://creatomate.com/docs/tutorials/no-code) [Code](https://creatomate.com/docs/tutorials/code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Make](https://creatomate.com/docs/tutorials/make) [n8n](https://creatomate.com/docs/tutorials/n8n) [Social media](https://creatomate.com/docs/tutorials) [AI](https://creatomate.com/docs/tutorials/ai) [Personalization](https://creatomate.com/docs/tutorials/personalization)

[![](https://creatomate.com/assets/blog/how-to-automatically-create-youtube-shorts-using-make/image.svg)](https://creatomate.com/blog/how-to-automatically-create-youtube-shorts-using-make)

[How to Automatically Create YouTube Shorts using Make\\
\\
In this video automation tutorial, you'll learn how to generate short-form videos from text and media for posting on YouTube using Make.com (Integromat).](https://creatomate.com/blog/how-to-automatically-create-youtube-shorts-using-make)

[![](https://creatomate.com/assets/blog/using-ai-and-automation-to-create-social-media-videos-every-day/image.svg)](https://creatomate.com/blog/using-ai-and-automation-to-create-social-media-videos-every-day)

[Using AI and Automation to Create Social Media Videos Every Day\\
\\
In this no-code tutorial, you'll learn how to automatically create YouTube Shorts, TikTok videos, and Instagram Reels daily using ChatGPT, Zapier, and Creatomate.](https://creatomate.com/blog/using-ai-and-automation-to-create-social-media-videos-every-day)

[![](https://creatomate.com/assets/blog/how-to-use-ai-to-automate-videos-for-shorts-stories-and-reels/image.svg)](https://creatomate.com/blog/how-to-use-ai-to-automate-videos-for-shorts-stories-and-reels)

[How to use AI to Automate Videos for Shorts, Stories, and Reels\\
\\
In this video automation tutorial, you'll learn how to use AI to auto-generate videos for YouTube, TikTok, and Instagram using OpenAI, Creatomate, and Zapier.](https://creatomate.com/blog/how-to-use-ai-to-automate-videos-for-shorts-stories-and-reels)

## All Social Media Tutorials

[![How to Automatically Convert Text to Video using AI and Make.com](https://creatomate.com/assets/blog/how-to-automatically-convert-text-to-video-using-ai-and-make.com/image.svg)](https://creatomate.com/blog/how-to-automatically-convert-text-to-video-using-ai-and-make.com)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Automatically Convert Text to Video using AI and Make.com** \\
Learn how to build an automated text-to-video generator that turns a video topic into AI-powered shorts, complete with voiceovers, images, and subtitles.](https://creatomate.com/blog/how-to-automatically-convert-text-to-video-using-ai-and-make.com)

[![How to Turn Text Into Videos using AI and Zapier](https://creatomate.com/assets/blog/how-to-turn-text-into-videos-using-ai-and-zapier/image.svg)](https://creatomate.com/blog/how-to-turn-text-into-videos-using-ai-and-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Turn Text Into Videos using AI and Zapier** \\
Learn how to convert video topics into engaging Shorts, Stories, and Reels using ChatGPT, Zapier, and Creatomate.](https://creatomate.com/blog/how-to-turn-text-into-videos-using-ai-and-zapier)

[![How to Automatically Add Subtitles to Videos with n8n](https://creatomate.com/assets/blog/how-to-automatically-add-subtitles-to-videos-with-n8n/image.svg)](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-with-n8n)

[No-code](https://creatomate.com/docs/tutorials/no-code) [n8n](https://creatomate.com/docs/tutorials/n8n) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Automatically Add Subtitles to Videos with n8n** \\
In this tutorial, you'll learn how to auto-transcribe video and audio files to add animated word-by-word captions to social media videos using n8n and Creatomate.](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-with-n8n)

[![How to Create Videos with AI Voice Overs using n8n](https://creatomate.com/assets/blog/how-to-create-videos-with-ai-voice-overs-using-n8n/image.svg)](https://creatomate.com/blog/how-to-create-videos-with-ai-voice-overs-using-n8n)

[No-code](https://creatomate.com/docs/tutorials/no-code) [n8n](https://creatomate.com/docs/tutorials/n8n) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create Videos with AI Voice Overs using n8n** \\
In this tutorial, you'll learn how to automatically generate AI voiceover videos with animated subtitles using ElevenLabs' text-to-speech API, n8n, and Creatomate.](https://creatomate.com/blog/how-to-create-videos-with-ai-voice-overs-using-n8n)

[![How to Create AI Voice Over Videos using an API](https://creatomate.com/assets/blog/how-to-create-voice-over-videos-using-an-api/image.svg)](https://creatomate.com/blog/how-to-create-voice-over-videos-using-an-api)

[Code](https://creatomate.com/docs/tutorials/code) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create AI Voice Over Videos using an API** \\
In this tutorial, you'll learn how to create AI voiceover videos using ElevenLabs and Creatomate, all with just a single API request.](https://creatomate.com/blog/how-to-create-voice-over-videos-using-an-api)

[![How to Automatically Create YouTube Shorts with n8n](https://creatomate.com/assets/blog/how-to-automatically-create-youtube-shorts-with-n8n/image.svg)](https://creatomate.com/blog/how-to-automatically-create-youtube-shorts-with-n8n)

[Social media](https://creatomate.com/docs/tutorials/social-media) [n8n](https://creatomate.com/docs/tutorials/n8n) [No-code](https://creatomate.com/docs/tutorials/no-code)

[**How to Automatically Create YouTube Shorts with n8n** \\
Learn how to automate YouTube Shorts creation using n8n and Creatomate's video generation API.](https://creatomate.com/blog/how-to-automatically-create-youtube-shorts-with-n8n)

[![How to Auto-Create Dynamic Videos from Images using n8n](https://creatomate.com/assets/blog/how-to-auto-create-dynamic-videos-from-images-using-n8n/image.svg)](https://creatomate.com/blog/how-to-auto-create-dynamic-videos-from-images-using-n8n)

[Social media](https://creatomate.com/docs/tutorials/social-media) [n8n](https://creatomate.com/docs/tutorials/n8n) [No-code](https://creatomate.com/docs/tutorials/no-code)

[**How to Auto-Create Dynamic Videos from Images using n8n** \\
In this tutorial, you'll learn how to automatically turn a variable number of photos into a slideshow video using Airtable, n8n, and Creatomate.](https://creatomate.com/blog/how-to-auto-create-dynamic-videos-from-images-using-n8n)

[![How to Create AI-Generated Videos in Bulk](https://creatomate.com/assets/blog/how-to-create-ai-generated-videos-in-bulk/image.svg)](https://creatomate.com/blog/how-to-create-ai-generated-videos-in-bulk)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create AI-Generated Videos in Bulk** \\
Learn how to batch-create YouTube Shorts, TikTok videos, and Instagram Reels with ChatGPT, using AI-generated voiceovers, images, and subtitles.](https://creatomate.com/blog/how-to-create-ai-generated-videos-in-bulk)

[![How to Bulk-Create Shorts, Stories, & Reel Videos with ChatGPT](https://creatomate.com/assets/blog/how-to-create-videos-using-chatgpt/image.svg)](https://creatomate.com/blog/how-to-create-videos-using-chatgpt)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Bulk-Create Shorts, Stories, & Reel Videos with ChatGPT** \\
In this tutorial, you'll learn how to create AI-generated videos for YouTube, TikTok, and Instagram in bulk using text content created by ChatGPT.](https://creatomate.com/blog/how-to-create-videos-using-chatgpt)

[![How to Create Instagram Reels in Bulk](https://creatomate.com/assets/blog/how-to-batch-create-and-post-instagram-reels-using-make/image.svg)](https://creatomate.com/blog/how-to-batch-create-and-post-instagram-reels-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Create Instagram Reels in Bulk** \\
In this bulk generation tutorial, you'll learn how to create multiple Instagram Reels by simply adding text, images, and other content to a spreadsheet.](https://creatomate.com/blog/how-to-batch-create-and-post-instagram-reels-using-make)

[![Automatically Create & Post Instagram Reels using Make](https://creatomate.com/assets/blog/automatically-create-and-post-instagram-reels-using-make/image.svg)](https://creatomate.com/blog/automatically-create-and-post-instagram-reels-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**Automatically Create & Post Instagram Reels using Make** \\
In this video automation tutorial, you'll learn how to automate Instagram Reels using Make.com and Creatomate.](https://creatomate.com/blog/automatically-create-and-post-instagram-reels-using-make)

[![Auto-Generate News Summary Videos using AI and Make.com](https://creatomate.com/assets/blog/auto-generate-news-summary-videos-using-ai-and-make.com/image.svg)](https://creatomate.com/blog/auto-generate-news-summary-videos-using-ai-and-make.com)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**Auto-Generate News Summary Videos using AI and Make.com** \\
Learn how to automate the creation of daily news videos for social media from written articles (RSS feed items) using ChatGPT, Make, and Creatomate.](https://creatomate.com/blog/auto-generate-news-summary-videos-using-ai-and-make.com)

[![How to Create Videos from New RSS Feed Items using Zapier](https://creatomate.com/assets/blog/how-to-create-videos-from-new-rss-feed-items-using-zapier/image.svg)](https://creatomate.com/blog/how-to-create-videos-from-new-rss-feed-items-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Social media](https://creatomate.com/docs/tutorials/social-media) [Zapier](https://creatomate.com/docs/tutorials/zapier)

[**How to Create Videos from New RSS Feed Items using Zapier** \\
Learn how to automate news video creation by turning RSS feed posts into short, engaging highlight videos for social media with Zapier and Creatomate.](https://creatomate.com/blog/how-to-create-videos-from-new-rss-feed-items-using-zapier)

[![Automated Content Creation using Google Sheets and Make.com](https://creatomate.com/assets/blog/automated-content-creation-using-google-sheets-and-make.com/image.svg)](https://creatomate.com/blog/automated-content-creation-using-google-sheets-and-make.com)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**Automated Content Creation using Google Sheets and Make.com** \\
Learn how to auto-generate videos and images for social media, personalization, outreach, and more using Google Sheets, Make.com, and Creatomate.](https://creatomate.com/blog/automated-content-creation-using-google-sheets-and-make.com)

[![How to Automate Content Creation with Airtable and Zapier](https://creatomate.com/assets/blog/how-to-automate-content-creation-with-airtable-and-zapier/image.svg)](https://creatomate.com/blog/how-to-automate-content-creation-with-airtable-and-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automate Content Creation with Airtable and Zapier** \\
Learn how to auto-generate videos and images for social media (Instagram, YouTube Shorts, TikTok, and Facebook) with Airtable, Zapier, and Creatomate.](https://creatomate.com/blog/how-to-automate-content-creation-with-airtable-and-zapier)

[![How to Automate Content Creation with Airtable and Make.com](https://creatomate.com/assets/blog/how-to-automate-content-creation-with-airtable-and-make.com/image.svg)](https://creatomate.com/blog/how-to-automate-content-creation-with-airtable-and-make.com)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automate Content Creation with Airtable and Make.com** \\
Learn how to build an automation system that creates social media posts (for Instagram, Facebook, YouTube, and TikTok) using Airtable and Make.com.](https://creatomate.com/blog/how-to-automate-content-creation-with-airtable-and-make.com)

[![Auto-Create and Schedule Social Media Posts with Google Sheets](https://creatomate.com/assets/blog/auto-create-and-schedule-social-media-posts-using-google-sheets/image.svg)](https://creatomate.com/blog/auto-create-and-schedule-social-media-posts-using-google-sheets)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**Auto-Create and Schedule Social Media Posts with Google Sheets** \\
In this tutorial, you'll learn how to build an automation system that creates, schedules, and posts social media content using Google Sheets and Make.com.](https://creatomate.com/blog/auto-create-and-schedule-social-media-posts-using-google-sheets)

[![Use ChatGPT to Auto-Create Social Media Content with Zapier](https://creatomate.com/assets/blog/use-chatgpt-to-auto-create-social-media-content-with-zapier/image.svg)](https://creatomate.com/blog/use-chatgpt-to-auto-create-social-media-content-with-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**Use ChatGPT to Auto-Create Social Media Content with Zapier** \\
Learn how to use OpenAI's ChatGPT to automatically generate videos for Instagram, TikTok, and YouTube Shorts using Zapier and Creatomate.](https://creatomate.com/blog/use-chatgpt-to-auto-create-social-media-content-with-zapier)

[![How to Automatically Create Facebook Posts using Make](https://creatomate.com/assets/blog/how-to-automatically-create-facebook-posts-using-make/image.svg)](https://creatomate.com/blog/how-to-automatically-create-facebook-posts-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create Facebook Posts using Make** \\
In this tutorial, you'll learn how to auto-generate videos and images for your Facebook posts using Creatomate and Make.com.](https://creatomate.com/blog/how-to-automatically-create-facebook-posts-using-make)

[![How to Create Videos with DALL·E Images using Make.com](https://creatomate.com/assets/blog/how-to-create-videos-with-dalle-images-using-make.com/image.svg)](https://creatomate.com/blog/how-to-create-videos-with-dalle-images-using-make.com)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create Videos with DALL·E Images using Make.com** \\
In this tutorial, you'll learn how to automatically create DALL·E images and turn them into social media videos using Make.com and Creatomate.](https://creatomate.com/blog/how-to-create-videos-with-dalle-images-using-make.com)

[![How to Automatically Create and Post YouTube Shorts using Zapier](https://creatomate.com/assets/blog/how-to-automatically-create-and-post-youtube-shorts-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-create-and-post-youtube-shorts-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create and Post YouTube Shorts using Zapier** \\
In this tutorial, you’ll learn how to set up a YouTube Shorts automation that creates and posts videos from text and media using Zapier and Creatomate.](https://creatomate.com/blog/how-to-automatically-create-and-post-youtube-shorts-using-zapier)

[![TikTok Automation: How to Create TikTok Videos using AI](https://creatomate.com/assets/blog/tiktok-automation-how-to-create-tiktok-videos-using-ai/image.svg)](https://creatomate.com/blog/tiktok-automation-how-to-create-tiktok-videos-using-ai)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**TikTok Automation: How to Create TikTok Videos using AI** \\
In this no-code tutorial, you'll learn how to build a TikTok automation system that creates, schedules, and posts AI-generated TikTok videos.](https://creatomate.com/blog/tiktok-automation-how-to-create-tiktok-videos-using-ai)

[![How to Transcribe Video & Audio Files using Whisper and Make](https://creatomate.com/assets/blog/how-to-transcribe-video-and-audio-files-using-whisper-and-make/image.svg)](https://creatomate.com/blog/how-to-transcribe-video-and-audio-files-using-whisper-and-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Transcribe Video & Audio Files using Whisper and Make** \\
Learn how to use OpenAI's Whisper with Make.com to generate transcripts, and discover a more efficient method for creating subtitles for your videos.](https://creatomate.com/blog/how-to-transcribe-video-and-audio-files-using-whisper-and-make)

[![How to Automate Instagram Stories (No-Code Tutorial)](https://creatomate.com/assets/blog/how-to-automate-instagram-stories-no-code-tutorial/image.svg)](https://creatomate.com/blog/how-to-automate-instagram-stories-no-code-tutorial)

[Social media](https://creatomate.com/docs/tutorials/social-media) [No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier)

[**How to Automate Instagram Stories (No-Code Tutorial)** \\
In this tutorial, you'll learn how to build an automation system that creates, schedules, and publishes Instagram Stories using Zapier, Buffer, and Creatomate.](https://creatomate.com/blog/how-to-automate-instagram-stories-no-code-tutorial)

[![How to Automate YouTube Shorts with AI-Generated Videos](https://creatomate.com/assets/blog/how-to-automate-youtube-shorts-with-ai-generated-videos/image.svg)](https://creatomate.com/blog/how-to-automate-youtube-shorts-with-ai-generated-videos)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Automate YouTube Shorts with AI-Generated Videos** \\
In this no-code tutorial, you'll learn how to build an AI YouTube Shorts automation using ChatGPT, Zapier, and Airtable.](https://creatomate.com/blog/how-to-automate-youtube-shorts-with-ai-generated-videos)

[![How to Use Stable Diffusion to Create Videos with Zapier](https://creatomate.com/assets/blog/how-to-use-stable-diffusion-to-create-videos-with-zapier/image.svg)](https://creatomate.com/blog/how-to-use-stable-diffusion-to-create-videos-with-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Use Stable Diffusion to Create Videos with Zapier** \\
In this tutorial, we'll explore generating stock video using generative AI (text-to-video) using Stability AI, Zapier, and Creatomate to auto-generate social media videos.](https://creatomate.com/blog/how-to-use-stable-diffusion-to-create-videos-with-zapier)

[![How to Create Videos using Text-to-Speech AI and Zapier](https://creatomate.com/assets/blog/how-to-create-videos-using-text-to-speech-ai-and-zapier/image.svg)](https://creatomate.com/blog/how-to-create-videos-using-text-to-speech-ai-and-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create Videos using Text-to-Speech AI and Zapier** \\
In this tutorial, you'll learn how to automatically turn text into spoken audio using OpenAI's text-to-speech API, to create voiceover videos using Zapier and Creatomate.](https://creatomate.com/blog/how-to-create-videos-using-text-to-speech-ai-and-zapier)

[![How to Create Videos with AI Voice Overs using Zapier](https://creatomate.com/assets/blog/how-to-create-videos-with-ai-voice-overs-using-zapier/image.svg)](https://creatomate.com/blog/how-to-create-videos-with-ai-voice-overs-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create Videos with AI Voice Overs using Zapier** \\
In this no-code tutorial, you'll learn how to automatically generate AI voiceover videos using ElevenLabs' text-to-speech API, Creatomate, and Zapier.](https://creatomate.com/blog/how-to-create-videos-with-ai-voice-overs-using-zapier)

[![How to Auto-Generate and Post Quote Videos on Instagram](https://creatomate.com/assets/blog/how-to-auto-generate-and-post-quote-videos-for-social-media/image.svg)](https://creatomate.com/blog/how-to-auto-generate-and-post-quote-videos-for-social-media)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Auto-Generate and Post Quote Videos on Instagram** \\
In this no-code tutorial, you'll learn how to automatically create quote videos and post them as Instagram Reels using Make.com and Creatomate.](https://creatomate.com/blog/how-to-auto-generate-and-post-quote-videos-for-social-media)

[![How to Generate Subtitles using Whisper and Zapier](https://creatomate.com/assets/blog/how-to-generate-subtitles-using-whisper-and-zapier/image.svg)](https://creatomate.com/blog/how-to-generate-subtitles-using-whisper-and-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Generate Subtitles using Whisper and Zapier** \\
In this tutorial, you'll learn how to automatically transcribe video to text using the Whisper API, OpenAI's speech-to-text AI service, and Zapier.](https://creatomate.com/blog/how-to-generate-subtitles-using-whisper-and-zapier)

[![How to Use AI Images from DALL·E to Create Videos with Zapier](https://creatomate.com/assets/blog/how-to-use-ai-images-from-dalle-to-create-videos-with-zapier/image.svg)](https://creatomate.com/blog/how-to-use-ai-images-from-dalle-to-create-videos-with-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Use AI Images from DALL·E to Create Videos with Zapier** \\
Learn how to auto-generate YouTube Shorts, TikTok videos, and Instagram Reels with AI-generated images from DALL-E (OpenAI) using Zapier and Creatomate.](https://creatomate.com/blog/how-to-use-ai-images-from-dalle-to-create-videos-with-zapier)

[![How to Create AI-Generated Videos using ChatGPT and Make.com](https://creatomate.com/assets/blog/how-to-create-ai-generated-videos-using-chatgpt-and-make/image.svg)](https://creatomate.com/blog/how-to-create-ai-generated-videos-using-chatgpt-and-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create AI-Generated Videos using ChatGPT and Make.com** \\
Learn how to automatically generate YouTube Shorts, TikTok videos, and Instagram Reels using ChatGPT, DALL·E (optional), and Make.com (Integromat).](https://creatomate.com/blog/how-to-create-ai-generated-videos-using-chatgpt-and-make)

[![How to Use Stock Videos and Photos from Pexels with Zapier](https://creatomate.com/assets/blog/how-to-use-stock-videos-and-photos-from-pexels-with-zapier/image.svg)](https://creatomate.com/blog/how-to-use-stock-videos-and-photos-from-pexels-with-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Use Stock Videos and Photos from Pexels with Zapier** \\
Learn how to use the Pexels API to randomly pick images and video footage for creating videos using Zapier and Creatomate.](https://creatomate.com/blog/how-to-use-stock-videos-and-photos-from-pexels-with-zapier)

[![How to Automatically Add Subtitles to Videos using Make](https://creatomate.com/assets/blog/how-to-automatically-add-subtitles-to-videos-using-make/image.svg)](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Automatically Add Subtitles to Videos using Make** \\
This video automation tutorial shows you how to auto-transcribe video and audio files to add animated word-by-word captions to social media videos using Make.com (Integromat).](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-using-make)

[![How to Automatically Create TikTok Videos using Make.com](https://creatomate.com/assets/blog/how-to-automatically-create-tiktok-videos-using-make/image.svg)](https://creatomate.com/blog/how-to-automatically-create-tiktok-videos-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create TikTok Videos using Make.com** \\
In this tutorial, you'll learn how to use Make.com (Integromat) to generate TikTok videos using Creatomate's video automation API.](https://creatomate.com/blog/how-to-automatically-create-tiktok-videos-using-make)

[![How to Create TikTok Videos in Bulk](https://creatomate.com/assets/blog/how-to-create-tiktok-videos-in-bulk/image.svg)](https://creatomate.com/blog/how-to-create-tiktok-videos-in-bulk)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Create TikTok Videos in Bulk** \\
In this video automation tutorial, you'll learn how to batch-generate many TikTok videos using a simple spreadsheet or CSV file.](https://creatomate.com/blog/how-to-create-tiktok-videos-in-bulk)

[![How to Add Subtitles to Social Media Videos in Bulk](https://creatomate.com/assets/blog/how-to-add-subtitles-to-social-media-videos-in-bulk/image.svg)](https://creatomate.com/blog/how-to-add-subtitles-to-social-media-videos-in-bulk)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Add Subtitles to Social Media Videos in Bulk** \\
Learn how to automatically generate animated word-by-word captions for many YouTube, TikTok, and Instagram videos at once using a spreadsheet or CSV file.](https://creatomate.com/blog/how-to-add-subtitles-to-social-media-videos-in-bulk)

[![How to Automatically Create Facebook Posts using Zapier](https://creatomate.com/assets/blog/how-to-automatically-create-facebook-posts-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-create-facebook-posts-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create Facebook Posts using Zapier** \\
In this tutorial, you'll learn how to auto-generate videos and images for posting on your Facebook page using Zapier and Creatomate](https://creatomate.com/blog/how-to-automatically-create-facebook-posts-using-zapier)

[![How to Auto-Generate Instagram Posts using Make](https://creatomate.com/assets/blog/how-to-automatically-create-instagram-posts-using-make/image.svg)](https://creatomate.com/blog/how-to-automatically-create-instagram-posts-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Auto-Generate Instagram Posts using Make** \\
In this tutorial, you'll learn how to automatically create images, videos, and Reels for posting on Instagram using Make.com (Integromat) and Creatomate.](https://creatomate.com/blog/how-to-automatically-create-instagram-posts-using-make)

[![How to Create YouTube Shorts in Bulk](https://creatomate.com/assets/blog/how-to-create-youtube-shorts-in-bulk/image.svg)](https://creatomate.com/blog/how-to-create-youtube-shorts-in-bulk)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Create YouTube Shorts in Bulk** \\
In this video automation tutorial, you'll learn how to batch-generate YouTube Shorts using a simple spreadsheet or CSV file.](https://creatomate.com/blog/how-to-create-youtube-shorts-in-bulk)

[![How to Automatically Add Subtitles to Videos using Zapier](https://creatomate.com/assets/blog/how-to-automatically-add-subtitles-to-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Automatically Add Subtitles to Videos using Zapier** \\
Learn how to auto-transcribe video and audio files to add animated word-by-word captions to your social media videos using Zapier and Creatomate.](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-using-zapier)

[![How to Automatically Create and Post TikTok Videos using Zapier](https://creatomate.com/assets/blog/how-to-automatically-create-and-post-tiktok-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-create-and-post-tiktok-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create and Post TikTok Videos using Zapier** \\
Learn how to set up an automated no-code workflow to generate and share TikTok videos using Zapier Tables, Buffer, and video automation.](https://creatomate.com/blog/how-to-automatically-create-and-post-tiktok-videos-using-zapier)

[![How To Create E-commerce Product Videos In Bulk](https://creatomate.com/assets/blog/how-to-create-e-commerce-product-videos-in-bulk/image.svg)](https://creatomate.com/blog/how-to-create-e-commerce-product-videos-in-bulk)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How To Create E-commerce Product Videos In Bulk** \\
Learn how to auto-generate social media videos, video ads, and product listing videos at scale for Shopify, WooCommerce, BigCommerce, and more.](https://creatomate.com/blog/how-to-create-e-commerce-product-videos-in-bulk)

[![How To Create Videos From Images Using Zapier](https://creatomate.com/assets/blog/how-to-create-videos-from-images-using-zapier/image.svg)](https://creatomate.com/blog/how-to-create-videos-from-images-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How To Create Videos From Images Using Zapier** \\
In this no-code tutorial, you'll learn how to convert images to videos using Zapier and Creatomate, which are automatically posted on social media.](https://creatomate.com/blog/how-to-create-videos-from-images-using-zapier)

[![How To Automatically Create Instagram Posts Using Zapier](https://creatomate.com/assets/blog/how-to-automatically-create-instagram-posts-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-create-instagram-posts-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How To Automatically Create Instagram Posts Using Zapier** \\
Learn how to set up an automated Zapier workflow to auto-generate and post Instagram videos and images using Airtable, SocialBee, and Creatomate.](https://creatomate.com/blog/how-to-automatically-create-instagram-posts-using-zapier)

[![How To Auto-Create Ecommerce Product Videos Using Zapier](https://creatomate.com/assets/blog/how-to-auto-create-e-commerce-product-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-auto-create-e-commerce-product-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How To Auto-Create Ecommerce Product Videos Using Zapier** \\
Learn how to automate ecommerce product videos and post them on social media using Zapier (Shopify, WooCommerce, and BigCommerce webshops).](https://creatomate.com/blog/how-to-auto-create-e-commerce-product-videos-using-zapier)

[![How To Auto-Create Real Estate Listing Videos Using Zapier](https://creatomate.com/assets/blog/how-to-auto-create-real-estate-listing-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-auto-create-real-estate-listing-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How To Auto-Create Real Estate Listing Videos Using Zapier** \\
Learn how to automatically generate real estate videos from property listing data to share on social media using Zapier, Google Sheets, and Creatomate.](https://creatomate.com/blog/how-to-auto-create-real-estate-listing-videos-using-zapier)

[![How to Automatically Turn Blogs and Articles into Videos using AI](https://creatomate.com/assets/blog/how-to-automatically-turn-blogs-and-articles-into-videos-using-ai/image.svg)](https://creatomate.com/blog/how-to-automatically-turn-blogs-and-articles-into-videos-using-ai)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Automatically Turn Blogs and Articles into Videos using AI** \\
In this tutorial, we'll use AI to summarize a web page, then convert it to a video using Zapier. This is great for turning articles, blogs, and product pages into social media videos.](https://creatomate.com/blog/how-to-automatically-turn-blogs-and-articles-into-videos-using-ai)

[![Using ChatGPT's API to Auto-Create Social Media Videos by Code](https://creatomate.com/assets/blog/using-chatgpt-api-to-auto-create-social-media-videos-by-code/image.svg)](https://creatomate.com/blog/using-chatgpt-api-to-auto-create-social-media-videos-by-code)

[Code](https://creatomate.com/docs/tutorials/code) [Node.js](https://creatomate.com/docs/tutorials/node.js) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**Using ChatGPT's API to Auto-Create Social Media Videos by Code** \\
Learn how to use GPT-3 and GPT-4 to auto-generate Instagram Reels & Stories, YouTube Shorts, and TikTok videos using the OpenAI API and Node.js, PHP, or Python.](https://creatomate.com/blog/using-chatgpt-api-to-auto-create-social-media-videos-by-code)

[![How to Bulk-Create Visual Content for Social Media](https://creatomate.com/assets/blog/how-to-bulk-create-visual-content-for-social-media/image.svg)](https://creatomate.com/blog/how-to-bulk-create-visual-content-for-social-media)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Bulk-Create Visual Content for Social Media** \\
Learn how to batch-create videos, images, and GIFs for Instagram, TikTok, YouTube, Twitter, and Facebook using a simple bulk generation spreadsheet.](https://creatomate.com/blog/how-to-bulk-create-visual-content-for-social-media)

[![How to Batch-Create Videos for Shorts, Stories, and Reels](https://creatomate.com/assets/blog/how-to-batch-create-videos-for-shorts-stories-and-reels/image.svg)](https://creatomate.com/blog/how-to-batch-create-videos-for-shorts-stories-and-reels)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Batch-Create Videos for Shorts, Stories, and Reels** \\
Learn how to bulk-generate short-form vertical videos (9:16) for Instagram, TikTok and YouTube using a simple video automation spreadsheet.](https://creatomate.com/blog/how-to-batch-create-videos-for-shorts-stories-and-reels)

[![How to Automatically Create Real Estate Listing Videos](https://creatomate.com/assets/blog/how-to-automatically-create-real-estate-listing-videos/image.svg)](https://creatomate.com/blog/how-to-automatically-create-real-estate-listing-videos)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Make](https://creatomate.com/docs/tutorials/make) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create Real Estate Listing Videos** \\
Learn how to automate real estate videos using a simple spreadsheet that turns property listings into short videos for social media.](https://creatomate.com/blog/how-to-automatically-create-real-estate-listing-videos)

[![How to Auto-Generate Social Media Videos from Customer Reviews](https://creatomate.com/assets/blog/how-to-auto-generate-social-media-videos-from-customer-reviews/image.svg)](https://creatomate.com/blog/how-to-auto-generate-social-media-videos-from-customer-reviews)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Make](https://creatomate.com/docs/tutorials/make) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Auto-Generate Social Media Videos from Customer Reviews** \\
This tutorial shows how to turn reviews (Google My Business, Etsy, TrustPilot, G2, Yelp, etc.) into video shorts for Instagram, TikTok, Twitter, Facebook and more using video automation.](https://creatomate.com/blog/how-to-auto-generate-social-media-videos-from-customer-reviews)

[![How to Auto-Post Tweets as Instagram Videos](https://creatomate.com/assets/blog/how-to-auto-post-tweets-as-instagram-videos/image.svg)](https://creatomate.com/blog/how-to-auto-post-tweets-as-instagram-videos)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Auto-Post Tweets as Instagram Videos** \\
Learn how to set up an automated workflow that turns Twitter posts into social media videos for Instagram using Make (Integromat) and Creatomate.](https://creatomate.com/blog/how-to-auto-post-tweets-as-instagram-videos)

[![Using Node.js to Generate Instagram, YouTube, or TikTok Videos](https://creatomate.com/assets/blog/use-nodejs-to-generate-instagram-youtube-or-tiktok-videos/image.svg)](https://creatomate.com/blog/use-nodejs-to-generate-instagram-youtube-or-tiktok-videos)

[Code](https://creatomate.com/docs/tutorials/code) [Node.js](https://creatomate.com/docs/tutorials/node.js) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**Using Node.js to Generate Instagram, YouTube, or TikTok Videos** \\
Learn how to use Node.js to programmatically create story videos for posting on social media, such as Instagram Stories, YouTube Shorts, or TikTok videos.](https://creatomate.com/blog/use-nodejs-to-generate-instagram-youtube-or-tiktok-videos)

[![How to Automatically Create and Post Social Media Videos with Zapier](https://creatomate.com/assets/blog/how-to-automatically-create-and-post-social-media-videos-with-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-create-and-post-social-media-videos-with-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create and Post Social Media Videos with Zapier** \\
In this no-code tutorial, you'll learn how to automatically generate Twitter, Facebook, and YouTube videos using Airtable and Zapier.](https://creatomate.com/blog/how-to-automatically-create-and-post-social-media-videos-with-zapier)

[![How to Automate Video Creation with n8n](https://creatomate.com/assets/blog/how-to-automate-video-creation-with-n8n/image.svg)](https://creatomate.com/blog/how-to-automate-video-creation-with-n8n)

[Getting started](https://creatomate.com/docs/tutorials/getting-started) [n8n](https://creatomate.com/docs/tutorials/n8n) [Social media](https://creatomate.com/docs/tutorials/social-media) [No-code](https://creatomate.com/docs/tutorials/no-code)

[**How to Automate Video Creation with n8n** \\
In this tutorial, you'll learn how to generate videos through n8n, and optionally post them to Slack or social media.](https://creatomate.com/blog/how-to-automate-video-creation-with-n8n)

[![How to Automate Video Creation with Pabbly](https://creatomate.com/assets/blog/how-to-automate-video-creation-with-pabbly/image.svg)](https://creatomate.com/blog/how-to-automate-video-creation-with-pabbly)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Social media](https://creatomate.com/docs/tutorials/social-media) [Getting started](https://creatomate.com/docs/tutorials/getting-started)

[**How to Automate Video Creation with Pabbly** \\
In this no-code tutorial, you will learn how to create videos using Pabbly, for example to automate social media video.](https://creatomate.com/blog/how-to-automate-video-creation-with-pabbly)

[![How to Create Twitter Videos using Zapier and (Google) Forms](https://creatomate.com/assets/blog/how-to-create-twitter-videos-using-zapier-and-google-forms/image.svg)](https://creatomate.com/blog/how-to-create-twitter-videos-using-zapier-and-google-forms)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Create Twitter Videos using Zapier and (Google) Forms** \\
This tutorial shows how to create videos through the use of a form (similar to Google Forms or Typeform), which will then be automatically posted to Twitter via Zapier.](https://creatomate.com/blog/how-to-create-twitter-videos-using-zapier-and-google-forms)

[![How to Tweet a Video for New WordPress Posts using Zapier](https://creatomate.com/assets/blog/how-to-tweet-a-video-for-new-wordpress-posts-using-zapier/image.svg)](https://creatomate.com/blog/how-to-tweet-a-video-for-new-wordpress-posts-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Tweet a Video for New WordPress Posts using Zapier** \\
This no-code tutorial shows how to automatically create and post a Twitter video every time a new post is published on WordPress using Zapier.](https://creatomate.com/blog/how-to-tweet-a-video-for-new-wordpress-posts-using-zapier)

[![Generate Text-to-Speech Video using Node.js and AWS Polly](https://creatomate.com/assets/blog/generate-text-to-speech-video-using-node.js-and-aws-polly/image.svg)](https://creatomate.com/blog/generate-text-to-speech-video-using-node.js-and-aws-polly)

[Code](https://creatomate.com/docs/tutorials/code) [Node.js](https://creatomate.com/docs/tutorials/node.js) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**Generate Text-to-Speech Video using Node.js and AWS Polly** \\
This tutorial shows how to use code to generate voice over videos for YouTube, Instagram, TikTok, and other platforms.](https://creatomate.com/blog/generate-text-to-speech-video-using-node.js-and-aws-polly)
---
url: "https://creatomate.com/docs/tutorials"
title: "Guides on Video & Image Automation - Creatomate"
---

[Creatomate](https://creatomate.com/)

Get started

Tutorials

# Guides on Video & Image Automation

Hands-on tutorials on automating your images and videos. Looking for something specific? Check out the filters below.

[Getting started](https://creatomate.com/docs/tutorials/getting-started) [No-code](https://creatomate.com/docs/tutorials/no-code) [Code](https://creatomate.com/docs/tutorials/code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Make](https://creatomate.com/docs/tutorials/make) [n8n](https://creatomate.com/docs/tutorials/n8n) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai) [Personalization](https://creatomate.com/docs/tutorials/personalization)

[![](https://creatomate.com/assets/blog/video-automation-3-ways-to-automate-video-creation/image.svg)](https://creatomate.com/blog/video-automation-3-ways-to-automate-video-creation)

[Video Automation: 3 Ways to Automate your Video Creation\\
\\
In this post, you'll learn what video automation is and how to automate video creation using a spreadsheet, a no-code platform (like Zapier), and an API.](https://creatomate.com/blog/video-automation-3-ways-to-automate-video-creation)

[![](https://creatomate.com/assets/blog/how-to-automate-video-creation-with-make/image.svg)](https://creatomate.com/blog/how-to-automate-video-creation-with-make)

[How to Automate Video Creation with Make.com\\
\\
In this tutorial, you'll learn how to create short-form video content using Make.com and Creatomate's video generation API.](https://creatomate.com/blog/how-to-automate-video-creation-with-make)

[![](https://creatomate.com/assets/blog/how-to-automate-video-creation-with-zapier/image.svg)](https://creatomate.com/blog/how-to-automate-video-creation-with-zapier)

[How to Automate Video Creation with Zapier\\
\\
In this no-code tutorial, you'll learn how to automatically generate any kind of marketing video using Zapier and Creatomate's video generation API.](https://creatomate.com/blog/how-to-automate-video-creation-with-zapier)

## All Tutorials

[![How to Automate Video Generation using an API](https://creatomate.com/assets/blog/how-to-automate-video-generation-using-an-api/image.svg)](https://creatomate.com/blog/how-to-automate-video-generation-using-an-api)

[Getting started](https://creatomate.com/docs/tutorials/getting-started) [Code](https://creatomate.com/docs/tutorials/code)

[**How to Automate Video Generation using an API** \\
In this tutorial, you'll learn how to use Creatomate, a cloud-based video rendering API, to create videos programmatically.](https://creatomate.com/blog/how-to-automate-video-generation-using-an-api)

[![How to Automate Video Creation with n8n](https://creatomate.com/assets/blog/how-to-automate-video-creation-with-n8n/image.svg)](https://creatomate.com/blog/how-to-automate-video-creation-with-n8n)

[Getting started](https://creatomate.com/docs/tutorials/getting-started) [n8n](https://creatomate.com/docs/tutorials/n8n) [Social media](https://creatomate.com/docs/tutorials/social-media) [No-code](https://creatomate.com/docs/tutorials/no-code)

[**How to Automate Video Creation with n8n** \\
In this tutorial, you'll learn how to generate videos through n8n, and optionally post them to Slack or social media.](https://creatomate.com/blog/how-to-automate-video-creation-with-n8n)

[![How to Create Many Videos in Bulk using a Spreadsheet](https://creatomate.com/assets/blog/how-to-create-many-videos-in-bulk-using-a-spreadsheet/image.svg)](https://creatomate.com/blog/how-to-create-many-videos-in-bulk-using-a-spreadsheet)

[Getting started](https://creatomate.com/docs/tutorials/getting-started) [No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk)

[**How to Create Many Videos in Bulk using a Spreadsheet** \\
This tutorial will show you how to mass-create videos using a simple spreadsheet or CSV file.](https://creatomate.com/blog/how-to-create-many-videos-in-bulk-using-a-spreadsheet)

[![How to Automate Image Generation (No-Code Tutorial)](https://creatomate.com/assets/blog/how-to-automate-image-generation-no-code-tutorial/image.svg)](https://creatomate.com/blog/how-to-automate-image-generation-no-code-tutorial)

[Getting started](https://creatomate.com/docs/tutorials/getting-started) [No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier)

[**How to Automate Image Generation (No-Code Tutorial)** \\
In this image automation tutorial, you'll learn how to automatically create any type of marketing image using Creatomate and Zapier.](https://creatomate.com/blog/how-to-automate-image-generation-no-code-tutorial)

[![Get Started with Creatomate's Video Generation API](https://creatomate.com/assets/blog/get-started-with-creatomate-video-generation-api/image.svg)](https://creatomate.com/blog/get-started-with-creatomate-video-generation-api)

[Getting started](https://creatomate.com/docs/tutorials/getting-started) [Code](https://creatomate.com/docs/tutorials/code)

[**Get Started with Creatomate's Video Generation API** \\
This tutorial shows how to get started with Creatomate's video generating API to create videos programmatically.](https://creatomate.com/blog/get-started-with-creatomate-video-generation-api)

[![How to use AI to Automate Videos for Shorts, Stories, and Reels](https://creatomate.com/assets/blog/how-to-use-ai-to-automate-videos-for-shorts-stories-and-reels/image.svg)](https://creatomate.com/blog/how-to-use-ai-to-automate-videos-for-shorts-stories-and-reels)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to use AI to Automate Videos for Shorts, Stories, and Reels** \\
In this video automation tutorial, you'll learn how to use AI to auto-generate videos for YouTube, TikTok, and Instagram using OpenAI, Creatomate, and Zapier.](https://creatomate.com/blog/how-to-use-ai-to-automate-videos-for-shorts-stories-and-reels)

[![How to Automatically Convert Text to Video using AI and Make.com](https://creatomate.com/assets/blog/how-to-automatically-convert-text-to-video-using-ai-and-make.com/image.svg)](https://creatomate.com/blog/how-to-automatically-convert-text-to-video-using-ai-and-make.com)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Automatically Convert Text to Video using AI and Make.com** \\
Learn how to build an automated text-to-video generator that turns a video topic into AI-powered shorts, complete with voiceovers, images, and subtitles.](https://creatomate.com/blog/how-to-automatically-convert-text-to-video-using-ai-and-make.com)

[![How to Turn Text Into Videos using AI and Zapier](https://creatomate.com/assets/blog/how-to-turn-text-into-videos-using-ai-and-zapier/image.svg)](https://creatomate.com/blog/how-to-turn-text-into-videos-using-ai-and-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Turn Text Into Videos using AI and Zapier** \\
Learn how to convert video topics into engaging Shorts, Stories, and Reels using ChatGPT, Zapier, and Creatomate.](https://creatomate.com/blog/how-to-turn-text-into-videos-using-ai-and-zapier)

[![How to Automatically Add Subtitles to Videos using an API](https://creatomate.com/assets/blog/how-to-automatically-add-subtitles-to-videos-using-an-api/image.svg)](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-using-an-api)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Automatically Add Subtitles to Videos using an API** \\
Learn how to auto-transcribe video and audio files to create animated, word-by-word captions for social media using Creatomate's video generation API.](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-using-an-api)

[![How to Automatically Add Subtitles to Videos with n8n](https://creatomate.com/assets/blog/how-to-automatically-add-subtitles-to-videos-with-n8n/image.svg)](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-with-n8n)

[No-code](https://creatomate.com/docs/tutorials/no-code) [n8n](https://creatomate.com/docs/tutorials/n8n) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Automatically Add Subtitles to Videos with n8n** \\
In this tutorial, you'll learn how to auto-transcribe video and audio files to add animated word-by-word captions to social media videos using n8n and Creatomate.](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-with-n8n)

[![How to Automatically Add Subtitles to Videos with Node.js](https://creatomate.com/assets/blog/how-to-automatically-add-subtitles-to-videos-with-nodejs/image.svg)](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-with-nodejs)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Automatically Add Subtitles to Videos with Node.js** \\
Learn how to auto-transcribe video and audio files to add animated captions to social media videos using Node.js and Creatomate's video generation API.](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-with-nodejs)

[![How to Automatically Add Subtitles to Videos with Python](https://creatomate.com/assets/blog/how-to-automatically-add-subtitles-to-videos-with-python/image.svg)](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-with-python)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Automatically Add Subtitles to Videos with Python** \\
Learn how to auto-transcribe video and audio files to add animated captions to social media videos using Python and Creatomate's video generation API.](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-with-python)

[![How to Create Videos with AI Voice Overs using n8n](https://creatomate.com/assets/blog/how-to-create-videos-with-ai-voice-overs-using-n8n/image.svg)](https://creatomate.com/blog/how-to-create-videos-with-ai-voice-overs-using-n8n)

[No-code](https://creatomate.com/docs/tutorials/no-code) [n8n](https://creatomate.com/docs/tutorials/n8n) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create Videos with AI Voice Overs using n8n** \\
In this tutorial, you'll learn how to automatically generate AI voiceover videos with animated subtitles using ElevenLabs' text-to-speech API, n8n, and Creatomate.](https://creatomate.com/blog/how-to-create-videos-with-ai-voice-overs-using-n8n)

[![How to Create Videos with AI Voice Overs using Node.js](https://creatomate.com/assets/blog/how-to-create-videos-with-ai-voice-overs-using-nodejs/image.svg)](https://creatomate.com/blog/how-to-create-videos-with-ai-voice-overs-using-nodejs)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Create Videos with AI Voice Overs using Node.js** \\
Learn how to automate videos with AI voiceovers, animated subtitles, and dynamic visuals using Node.js, ElevenLabs' text-to-speech API, and Creatomate.](https://creatomate.com/blog/how-to-create-videos-with-ai-voice-overs-using-nodejs)

[![How to Create Videos with AI Voice Overs using Python](https://creatomate.com/assets/blog/how-to-create-videos-with-ai-voice-overs-using-python/image.svg)](https://creatomate.com/blog/how-to-create-videos-with-ai-voice-overs-using-python)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Create Videos with AI Voice Overs using Python** \\
Learn how to automate videos with AI voiceovers, animated subtitles, and dynamic visuals using Python, ElevenLabs' text-to-speech API, and Creatomate.](https://creatomate.com/blog/how-to-create-videos-with-ai-voice-overs-using-python)

[![Create Videos with Voice Overs using Text-to-Speech AI and Make](https://creatomate.com/assets/blog/create-videos-with-voice-overs-using-text-to-speech-ai-and-make/image.svg)](https://creatomate.com/blog/create-videos-with-voice-overs-using-text-to-speech-ai-and-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [AI](https://creatomate.com/docs/tutorials/ai)

[**Create Videos with Voice Overs using Text-to-Speech AI and Make** \\
In this no-code tutorial, you'll learn how to automatically generate AI voiceover videos using ElevenLabs' text-to-speech API, Creatomate, and Make.com.](https://creatomate.com/blog/create-videos-with-voice-overs-using-text-to-speech-ai-and-make)

[![How to Create AI Voice Over Videos using an API](https://creatomate.com/assets/blog/how-to-create-voice-over-videos-using-an-api/image.svg)](https://creatomate.com/blog/how-to-create-voice-over-videos-using-an-api)

[Code](https://creatomate.com/docs/tutorials/code) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create AI Voice Over Videos using an API** \\
In this tutorial, you'll learn how to create AI voiceover videos using ElevenLabs and Creatomate, all with just a single API request.](https://creatomate.com/blog/how-to-create-voice-over-videos-using-an-api)

[![How to Automatically Create YouTube Shorts with n8n](https://creatomate.com/assets/blog/how-to-automatically-create-youtube-shorts-with-n8n/image.svg)](https://creatomate.com/blog/how-to-automatically-create-youtube-shorts-with-n8n)

[Social media](https://creatomate.com/docs/tutorials/social-media) [n8n](https://creatomate.com/docs/tutorials/n8n) [No-code](https://creatomate.com/docs/tutorials/no-code)

[**How to Automatically Create YouTube Shorts with n8n** \\
Learn how to automate YouTube Shorts creation using n8n and Creatomate's video generation API.](https://creatomate.com/blog/how-to-automatically-create-youtube-shorts-with-n8n)

[![How to Auto-Create Dynamic Videos from Images using n8n](https://creatomate.com/assets/blog/how-to-auto-create-dynamic-videos-from-images-using-n8n/image.svg)](https://creatomate.com/blog/how-to-auto-create-dynamic-videos-from-images-using-n8n)

[Social media](https://creatomate.com/docs/tutorials/social-media) [n8n](https://creatomate.com/docs/tutorials/n8n) [No-code](https://creatomate.com/docs/tutorials/no-code)

[**How to Auto-Create Dynamic Videos from Images using n8n** \\
In this tutorial, you'll learn how to automatically turn a variable number of photos into a slideshow video using Airtable, n8n, and Creatomate.](https://creatomate.com/blog/how-to-auto-create-dynamic-videos-from-images-using-n8n)

[![How to Automate Video Generation with Java](https://creatomate.com/assets/blog/how-to-automate-video-generation-with-java/image.svg)](https://creatomate.com/blog/how-to-automate-video-generation-with-java)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Automate Video Generation with Java** \\
In this tutorial, you'll learn how to create videos programmatically using Java and Creatomate's video generation API.](https://creatomate.com/blog/how-to-automate-video-generation-with-java)

[![How to Automate Video Generation with Go](https://creatomate.com/assets/blog/how-to-automate-video-generation-with-go/image.svg)](https://creatomate.com/blog/how-to-automate-video-generation-with-go)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Automate Video Generation with Go** \\
In this tutorial, you'll learn how to create videos programmatically using Golang and Creatomate's video generation API.](https://creatomate.com/blog/how-to-automate-video-generation-with-go)

[![How to Automate Video Generation with C#](https://creatomate.com/assets/blog/how-to-automate-video-generation-with-csharp/image.svg)](https://creatomate.com/blog/how-to-automate-video-generation-with-csharp)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Automate Video Generation with C\#** \\
In this tutorial, you'll learn how to create videos programmatically using C# and Creatomate's video generation API.](https://creatomate.com/blog/how-to-automate-video-generation-with-csharp)

[![How to Automate Video Generation with PHP](https://creatomate.com/assets/blog/how-to-automate-video-generation-with-php/image.svg)](https://creatomate.com/blog/how-to-automate-video-generation-with-php)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Automate Video Generation with PHP** \\
In this tutorial, you'll learn how to create videos programmatically using PHP and Creatomate's video generation API.](https://creatomate.com/blog/how-to-automate-video-generation-with-php)

[![How to Automate Video Generation with Ruby](https://creatomate.com/assets/blog/how-to-automate-video-generation-with-ruby/image.svg)](https://creatomate.com/blog/how-to-automate-video-generation-with-ruby)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Automate Video Generation with Ruby** \\
In this tutorial, you'll learn how to create videos programmatically using Ruby and Creatomate's video generation API.](https://creatomate.com/blog/how-to-automate-video-generation-with-ruby)

[![How to Automate Video Generation with Node.js](https://creatomate.com/assets/blog/how-to-automate-video-generation-with-nodejs/image.svg)](https://creatomate.com/blog/how-to-automate-video-generation-with-nodejs)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Automate Video Generation with Node.js** \\
In this tutorial, you'll learn how to create videos programmatically using Node.js (JavaScript) and Creatomate's video generation API.](https://creatomate.com/blog/how-to-automate-video-generation-with-nodejs)

[![How to Automate Video Generation with Python](https://creatomate.com/assets/blog/how-to-automate-video-generation-with-python/image.svg)](https://creatomate.com/blog/how-to-automate-video-generation-with-python)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Automate Video Generation with Python** \\
In this tutorial, you'll learn how to create dynamic videos through your Python script using Creatomate's video generation API.](https://creatomate.com/blog/how-to-automate-video-generation-with-python)

[![JSON-to-video: How to Create Videos from JSON](https://creatomate.com/assets/blog/json-to-video-how-to-create-videos-from-json/image.svg)](https://creatomate.com/blog/json-to-video-how-to-create-videos-from-json)

[Code](https://creatomate.com/docs/tutorials/code)

[**JSON-to-video: How to Create Videos from JSON** \\
Learn how to programmatically generate dynamic videos using JSON and Creatomate's video creation API.](https://creatomate.com/blog/json-to-video-how-to-create-videos-from-json)

[![How to Create AI-Generated Videos in Bulk](https://creatomate.com/assets/blog/how-to-create-ai-generated-videos-in-bulk/image.svg)](https://creatomate.com/blog/how-to-create-ai-generated-videos-in-bulk)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create AI-Generated Videos in Bulk** \\
Learn how to batch-create YouTube Shorts, TikTok videos, and Instagram Reels with ChatGPT, using AI-generated voiceovers, images, and subtitles.](https://creatomate.com/blog/how-to-create-ai-generated-videos-in-bulk)

[![How to Bulk-Create Shorts, Stories, & Reel Videos with ChatGPT](https://creatomate.com/assets/blog/how-to-create-videos-using-chatgpt/image.svg)](https://creatomate.com/blog/how-to-create-videos-using-chatgpt)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Bulk-Create Shorts, Stories, & Reel Videos with ChatGPT** \\
In this tutorial, you'll learn how to create AI-generated videos for YouTube, TikTok, and Instagram in bulk using text content created by ChatGPT.](https://creatomate.com/blog/how-to-create-videos-using-chatgpt)

[![How to Create Instagram Reels in Bulk](https://creatomate.com/assets/blog/how-to-batch-create-and-post-instagram-reels-using-make/image.svg)](https://creatomate.com/blog/how-to-batch-create-and-post-instagram-reels-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Create Instagram Reels in Bulk** \\
In this bulk generation tutorial, you'll learn how to create multiple Instagram Reels by simply adding text, images, and other content to a spreadsheet.](https://creatomate.com/blog/how-to-batch-create-and-post-instagram-reels-using-make)

[![Automatically Create & Post Instagram Reels using Make](https://creatomate.com/assets/blog/automatically-create-and-post-instagram-reels-using-make/image.svg)](https://creatomate.com/blog/automatically-create-and-post-instagram-reels-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**Automatically Create & Post Instagram Reels using Make** \\
In this video automation tutorial, you'll learn how to automate Instagram Reels using Make.com and Creatomate.](https://creatomate.com/blog/automatically-create-and-post-instagram-reels-using-make)

[![Auto-Generate News Summary Videos using AI and Make.com](https://creatomate.com/assets/blog/auto-generate-news-summary-videos-using-ai-and-make.com/image.svg)](https://creatomate.com/blog/auto-generate-news-summary-videos-using-ai-and-make.com)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**Auto-Generate News Summary Videos using AI and Make.com** \\
Learn how to automate the creation of daily news videos for social media from written articles (RSS feed items) using ChatGPT, Make, and Creatomate.](https://creatomate.com/blog/auto-generate-news-summary-videos-using-ai-and-make.com)

[![How to Create Videos from New RSS Feed Items using Zapier](https://creatomate.com/assets/blog/how-to-create-videos-from-new-rss-feed-items-using-zapier/image.svg)](https://creatomate.com/blog/how-to-create-videos-from-new-rss-feed-items-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Social media](https://creatomate.com/docs/tutorials/social-media) [Zapier](https://creatomate.com/docs/tutorials/zapier)

[**How to Create Videos from New RSS Feed Items using Zapier** \\
Learn how to automate news video creation by turning RSS feed posts into short, engaging highlight videos for social media with Zapier and Creatomate.](https://creatomate.com/blog/how-to-create-videos-from-new-rss-feed-items-using-zapier)

[![How to Auto-Generate Videos using Google Sheets and Zapier](https://creatomate.com/assets/blog/how-to-auto-generate-videos-using-google-sheets-and-zapier/image.svg)](https://creatomate.com/blog/how-to-auto-generate-videos-using-google-sheets-and-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Bulk](https://creatomate.com/docs/tutorials/bulk)

[**How to Auto-Generate Videos using Google Sheets and Zapier** \\
Learn how to use Zapier to automate video creation from Google Sheets data, generating content for social media, personalization, advertising, and more.](https://creatomate.com/blog/how-to-auto-generate-videos-using-google-sheets-and-zapier)

[![Automated Content Creation using Google Sheets and Make.com](https://creatomate.com/assets/blog/automated-content-creation-using-google-sheets-and-make.com/image.svg)](https://creatomate.com/blog/automated-content-creation-using-google-sheets-and-make.com)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**Automated Content Creation using Google Sheets and Make.com** \\
Learn how to auto-generate videos and images for social media, personalization, outreach, and more using Google Sheets, Make.com, and Creatomate.](https://creatomate.com/blog/automated-content-creation-using-google-sheets-and-make.com)

[![How to Automate Content Creation with Airtable and Zapier](https://creatomate.com/assets/blog/how-to-automate-content-creation-with-airtable-and-zapier/image.svg)](https://creatomate.com/blog/how-to-automate-content-creation-with-airtable-and-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automate Content Creation with Airtable and Zapier** \\
Learn how to auto-generate videos and images for social media (Instagram, YouTube Shorts, TikTok, and Facebook) with Airtable, Zapier, and Creatomate.](https://creatomate.com/blog/how-to-automate-content-creation-with-airtable-and-zapier)

[![How to Automate Content Creation with Airtable and Make.com](https://creatomate.com/assets/blog/how-to-automate-content-creation-with-airtable-and-make.com/image.svg)](https://creatomate.com/blog/how-to-automate-content-creation-with-airtable-and-make.com)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automate Content Creation with Airtable and Make.com** \\
Learn how to build an automation system that creates social media posts (for Instagram, Facebook, YouTube, and TikTok) using Airtable and Make.com.](https://creatomate.com/blog/how-to-automate-content-creation-with-airtable-and-make.com)

[![How to Automatically Turn Blogs and Articles into Videos using AI](https://creatomate.com/assets/blog/how-to-automatically-turn-blogs-and-articles-into-videos-using-ai/image.svg)](https://creatomate.com/blog/how-to-automatically-turn-blogs-and-articles-into-videos-using-ai)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Automatically Turn Blogs and Articles into Videos using AI** \\
In this tutorial, we'll use AI to summarize a web page, then convert it to a video using Zapier. This is great for turning articles, blogs, and product pages into social media videos.](https://creatomate.com/blog/how-to-automatically-turn-blogs-and-articles-into-videos-using-ai)

[![Auto-Generate Videos & Images in Multiple Languages with Zapier](https://creatomate.com/assets/blog/auto-generate-videos-and-images-in-multiple-languages-with-zapier/image.svg)](https://creatomate.com/blog/auto-generate-videos-and-images-in-multiple-languages-with-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [AI](https://creatomate.com/docs/tutorials/ai)

[**Auto-Generate Videos & Images in Multiple Languages with Zapier** \\
In this tutorial, you'll learn how to use OpenAI's ChatGPT to translate text for automated, multilingual video and image creation.](https://creatomate.com/blog/auto-generate-videos-and-images-in-multiple-languages-with-zapier)

[![Auto-Create and Schedule Social Media Posts with Google Sheets](https://creatomate.com/assets/blog/auto-create-and-schedule-social-media-posts-using-google-sheets/image.svg)](https://creatomate.com/blog/auto-create-and-schedule-social-media-posts-using-google-sheets)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**Auto-Create and Schedule Social Media Posts with Google Sheets** \\
In this tutorial, you'll learn how to build an automation system that creates, schedules, and posts social media content using Google Sheets and Make.com.](https://creatomate.com/blog/auto-create-and-schedule-social-media-posts-using-google-sheets)

[![Use ChatGPT to Auto-Create Social Media Content with Zapier](https://creatomate.com/assets/blog/use-chatgpt-to-auto-create-social-media-content-with-zapier/image.svg)](https://creatomate.com/blog/use-chatgpt-to-auto-create-social-media-content-with-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**Use ChatGPT to Auto-Create Social Media Content with Zapier** \\
Learn how to use OpenAI's ChatGPT to automatically generate videos for Instagram, TikTok, and YouTube Shorts using Zapier and Creatomate.](https://creatomate.com/blog/use-chatgpt-to-auto-create-social-media-content-with-zapier)

[![How to Automatically Create Facebook Posts using Make](https://creatomate.com/assets/blog/how-to-automatically-create-facebook-posts-using-make/image.svg)](https://creatomate.com/blog/how-to-automatically-create-facebook-posts-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create Facebook Posts using Make** \\
In this tutorial, you'll learn how to auto-generate videos and images for your Facebook posts using Creatomate and Make.com.](https://creatomate.com/blog/how-to-automatically-create-facebook-posts-using-make)

[![How to Create Videos with DALL·E Images using Make.com](https://creatomate.com/assets/blog/how-to-create-videos-with-dalle-images-using-make.com/image.svg)](https://creatomate.com/blog/how-to-create-videos-with-dalle-images-using-make.com)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create Videos with DALL·E Images using Make.com** \\
In this tutorial, you'll learn how to automatically create DALL·E images and turn them into social media videos using Make.com and Creatomate.](https://creatomate.com/blog/how-to-create-videos-with-dalle-images-using-make.com)

[![How to Automatically Create and Post YouTube Shorts using Zapier](https://creatomate.com/assets/blog/how-to-automatically-create-and-post-youtube-shorts-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-create-and-post-youtube-shorts-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create and Post YouTube Shorts using Zapier** \\
In this tutorial, you’ll learn how to set up a YouTube Shorts automation that creates and posts videos from text and media using Zapier and Creatomate.](https://creatomate.com/blog/how-to-automatically-create-and-post-youtube-shorts-using-zapier)

[![TikTok Automation: How to Create TikTok Videos using AI](https://creatomate.com/assets/blog/tiktok-automation-how-to-create-tiktok-videos-using-ai/image.svg)](https://creatomate.com/blog/tiktok-automation-how-to-create-tiktok-videos-using-ai)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**TikTok Automation: How to Create TikTok Videos using AI** \\
In this no-code tutorial, you'll learn how to build a TikTok automation system that creates, schedules, and posts AI-generated TikTok videos.](https://creatomate.com/blog/tiktok-automation-how-to-create-tiktok-videos-using-ai)

[![How to Transcribe Video & Audio Files using Whisper and Make](https://creatomate.com/assets/blog/how-to-transcribe-video-and-audio-files-using-whisper-and-make/image.svg)](https://creatomate.com/blog/how-to-transcribe-video-and-audio-files-using-whisper-and-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Transcribe Video & Audio Files using Whisper and Make** \\
Learn how to use OpenAI's Whisper with Make.com to generate transcripts, and discover a more efficient method for creating subtitles for your videos.](https://creatomate.com/blog/how-to-transcribe-video-and-audio-files-using-whisper-and-make)

[![How to Automate Instagram Stories (No-Code Tutorial)](https://creatomate.com/assets/blog/how-to-automate-instagram-stories-no-code-tutorial/image.svg)](https://creatomate.com/blog/how-to-automate-instagram-stories-no-code-tutorial)

[Social media](https://creatomate.com/docs/tutorials/social-media) [No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier)

[**How to Automate Instagram Stories (No-Code Tutorial)** \\
In this tutorial, you'll learn how to build an automation system that creates, schedules, and publishes Instagram Stories using Zapier, Buffer, and Creatomate.](https://creatomate.com/blog/how-to-automate-instagram-stories-no-code-tutorial)

[![How to Automate YouTube Shorts with AI-Generated Videos](https://creatomate.com/assets/blog/how-to-automate-youtube-shorts-with-ai-generated-videos/image.svg)](https://creatomate.com/blog/how-to-automate-youtube-shorts-with-ai-generated-videos)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Automate YouTube Shorts with AI-Generated Videos** \\
In this no-code tutorial, you'll learn how to build an AI YouTube Shorts automation using ChatGPT, Zapier, and Airtable.](https://creatomate.com/blog/how-to-automate-youtube-shorts-with-ai-generated-videos)

[![How to Use Stable Diffusion to Create Videos with Zapier](https://creatomate.com/assets/blog/how-to-use-stable-diffusion-to-create-videos-with-zapier/image.svg)](https://creatomate.com/blog/how-to-use-stable-diffusion-to-create-videos-with-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Use Stable Diffusion to Create Videos with Zapier** \\
In this tutorial, we'll explore generating stock video using generative AI (text-to-video) using Stability AI, Zapier, and Creatomate to auto-generate social media videos.](https://creatomate.com/blog/how-to-use-stable-diffusion-to-create-videos-with-zapier)

[![How to Create Videos using Text-to-Speech AI and Zapier](https://creatomate.com/assets/blog/how-to-create-videos-using-text-to-speech-ai-and-zapier/image.svg)](https://creatomate.com/blog/how-to-create-videos-using-text-to-speech-ai-and-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create Videos using Text-to-Speech AI and Zapier** \\
In this tutorial, you'll learn how to automatically turn text into spoken audio using OpenAI's text-to-speech API, to create voiceover videos using Zapier and Creatomate.](https://creatomate.com/blog/how-to-create-videos-using-text-to-speech-ai-and-zapier)

[![How to Create Videos with AI Voice Overs using Zapier](https://creatomate.com/assets/blog/how-to-create-videos-with-ai-voice-overs-using-zapier/image.svg)](https://creatomate.com/blog/how-to-create-videos-with-ai-voice-overs-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create Videos with AI Voice Overs using Zapier** \\
In this no-code tutorial, you'll learn how to automatically generate AI voiceover videos using ElevenLabs' text-to-speech API, Creatomate, and Zapier.](https://creatomate.com/blog/how-to-create-videos-with-ai-voice-overs-using-zapier)

[![How to Auto-Generate and Post Quote Videos on Instagram](https://creatomate.com/assets/blog/how-to-auto-generate-and-post-quote-videos-for-social-media/image.svg)](https://creatomate.com/blog/how-to-auto-generate-and-post-quote-videos-for-social-media)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Auto-Generate and Post Quote Videos on Instagram** \\
In this no-code tutorial, you'll learn how to automatically create quote videos and post them as Instagram Reels using Make.com and Creatomate.](https://creatomate.com/blog/how-to-auto-generate-and-post-quote-videos-for-social-media)

[![Using AI and Automation to Create Social Media Videos Every Day](https://creatomate.com/assets/blog/using-ai-and-automation-to-create-social-media-videos-every-day/image.svg)](https://creatomate.com/blog/using-ai-and-automation-to-create-social-media-videos-every-day)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**Using AI and Automation to Create Social Media Videos Every Day** \\
In this no-code tutorial, you'll learn how to automatically create YouTube Shorts, TikTok videos, and Instagram Reels daily using ChatGPT, Zapier, and Creatomate.](https://creatomate.com/blog/using-ai-and-automation-to-create-social-media-videos-every-day)

[![How to Generate Subtitles using Whisper and Zapier](https://creatomate.com/assets/blog/how-to-generate-subtitles-using-whisper-and-zapier/image.svg)](https://creatomate.com/blog/how-to-generate-subtitles-using-whisper-and-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Generate Subtitles using Whisper and Zapier** \\
In this tutorial, you'll learn how to automatically transcribe video to text using the Whisper API, OpenAI's speech-to-text AI service, and Zapier.](https://creatomate.com/blog/how-to-generate-subtitles-using-whisper-and-zapier)

[![How to Use AI Images from DALL·E to Create Videos with Zapier](https://creatomate.com/assets/blog/how-to-use-ai-images-from-dalle-to-create-videos-with-zapier/image.svg)](https://creatomate.com/blog/how-to-use-ai-images-from-dalle-to-create-videos-with-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Use AI Images from DALL·E to Create Videos with Zapier** \\
Learn how to auto-generate YouTube Shorts, TikTok videos, and Instagram Reels with AI-generated images from DALL-E (OpenAI) using Zapier and Creatomate.](https://creatomate.com/blog/how-to-use-ai-images-from-dalle-to-create-videos-with-zapier)

[![How to Create AI-Generated Videos using ChatGPT and Make.com](https://creatomate.com/assets/blog/how-to-create-ai-generated-videos-using-chatgpt-and-make/image.svg)](https://creatomate.com/blog/how-to-create-ai-generated-videos-using-chatgpt-and-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Create AI-Generated Videos using ChatGPT and Make.com** \\
Learn how to automatically generate YouTube Shorts, TikTok videos, and Instagram Reels using ChatGPT, DALL·E (optional), and Make.com (Integromat).](https://creatomate.com/blog/how-to-create-ai-generated-videos-using-chatgpt-and-make)

[![How to Use Stock Videos and Photos from Pexels with Zapier](https://creatomate.com/assets/blog/how-to-use-stock-videos-and-photos-from-pexels-with-zapier/image.svg)](https://creatomate.com/blog/how-to-use-stock-videos-and-photos-from-pexels-with-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Use Stock Videos and Photos from Pexels with Zapier** \\
Learn how to use the Pexels API to randomly pick images and video footage for creating videos using Zapier and Creatomate.](https://creatomate.com/blog/how-to-use-stock-videos-and-photos-from-pexels-with-zapier)

[![How to Automatically Add Subtitles to Videos using Make](https://creatomate.com/assets/blog/how-to-automatically-add-subtitles-to-videos-using-make/image.svg)](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Automatically Add Subtitles to Videos using Make** \\
This video automation tutorial shows you how to auto-transcribe video and audio files to add animated word-by-word captions to social media videos using Make.com (Integromat).](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-using-make)

[![How to Automatically Create TikTok Videos using Make.com](https://creatomate.com/assets/blog/how-to-automatically-create-tiktok-videos-using-make/image.svg)](https://creatomate.com/blog/how-to-automatically-create-tiktok-videos-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create TikTok Videos using Make.com** \\
In this tutorial, you'll learn how to use Make.com (Integromat) to generate TikTok videos using Creatomate's video automation API.](https://creatomate.com/blog/how-to-automatically-create-tiktok-videos-using-make)

[![How to Automatically Create YouTube Shorts using Make](https://creatomate.com/assets/blog/how-to-automatically-create-youtube-shorts-using-make/image.svg)](https://creatomate.com/blog/how-to-automatically-create-youtube-shorts-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create YouTube Shorts using Make** \\
In this video automation tutorial, you'll learn how to generate short-form videos from text and media for posting on YouTube using Make.com (Integromat).](https://creatomate.com/blog/how-to-automatically-create-youtube-shorts-using-make)

[![How to Create TikTok Videos in Bulk](https://creatomate.com/assets/blog/how-to-create-tiktok-videos-in-bulk/image.svg)](https://creatomate.com/blog/how-to-create-tiktok-videos-in-bulk)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Create TikTok Videos in Bulk** \\
In this video automation tutorial, you'll learn how to batch-generate many TikTok videos using a simple spreadsheet or CSV file.](https://creatomate.com/blog/how-to-create-tiktok-videos-in-bulk)

[![How to Add Subtitles to Social Media Videos in Bulk](https://creatomate.com/assets/blog/how-to-add-subtitles-to-social-media-videos-in-bulk/image.svg)](https://creatomate.com/blog/how-to-add-subtitles-to-social-media-videos-in-bulk)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Add Subtitles to Social Media Videos in Bulk** \\
Learn how to automatically generate animated word-by-word captions for many YouTube, TikTok, and Instagram videos at once using a spreadsheet or CSV file.](https://creatomate.com/blog/how-to-add-subtitles-to-social-media-videos-in-bulk)

[![How to Automatically Create Facebook Posts using Zapier](https://creatomate.com/assets/blog/how-to-automatically-create-facebook-posts-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-create-facebook-posts-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create Facebook Posts using Zapier** \\
In this tutorial, you'll learn how to auto-generate videos and images for posting on your Facebook page using Zapier and Creatomate](https://creatomate.com/blog/how-to-automatically-create-facebook-posts-using-zapier)

[![How to Auto-Generate Instagram Posts using Make](https://creatomate.com/assets/blog/how-to-automatically-create-instagram-posts-using-make/image.svg)](https://creatomate.com/blog/how-to-automatically-create-instagram-posts-using-make)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Auto-Generate Instagram Posts using Make** \\
In this tutorial, you'll learn how to automatically create images, videos, and Reels for posting on Instagram using Make.com (Integromat) and Creatomate.](https://creatomate.com/blog/how-to-automatically-create-instagram-posts-using-make)

[![How to Create YouTube Shorts in Bulk](https://creatomate.com/assets/blog/how-to-create-youtube-shorts-in-bulk/image.svg)](https://creatomate.com/blog/how-to-create-youtube-shorts-in-bulk)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Create YouTube Shorts in Bulk** \\
In this video automation tutorial, you'll learn how to batch-generate YouTube Shorts using a simple spreadsheet or CSV file.](https://creatomate.com/blog/how-to-create-youtube-shorts-in-bulk)

[![How to Automatically Add Subtitles to Videos using Zapier](https://creatomate.com/assets/blog/how-to-automatically-add-subtitles-to-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**How to Automatically Add Subtitles to Videos using Zapier** \\
Learn how to auto-transcribe video and audio files to add animated word-by-word captions to your social media videos using Zapier and Creatomate.](https://creatomate.com/blog/how-to-automatically-add-subtitles-to-videos-using-zapier)

[![How to Create Images with Make.com (Integromat)](https://creatomate.com/assets/blog/how-to-create-images-with-make/image.svg)](https://creatomate.com/blog/how-to-create-images-with-make)

[Getting started](https://creatomate.com/docs/tutorials/getting-started) [No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make)

[**How to Create Images with Make.com (Integromat)** \\
Learn how to auto-generate marketing images using Make.com (formerly Integromat) and Creatomate, which will then be posted on social media.](https://creatomate.com/blog/how-to-create-images-with-make)

[![How to Build a Video Editor in JavaScript](https://creatomate.com/assets/blog/how-to-build-a-video-editor-in-javascript/image.svg)](https://creatomate.com/blog/how-to-build-a-video-editor-in-javascript)

[Code](https://creatomate.com/docs/tutorials/code)

[**How to Build a Video Editor in JavaScript** \\
Learn how to build a web-based video editor with JavaScript, to render videos in the browser and export them as MP4. While I'll be using React, this will work with any frontend library such as Svelte, Vue, and Angular.](https://creatomate.com/blog/how-to-build-a-video-editor-in-javascript)

[![How to Automatically Create and Post TikTok Videos using Zapier](https://creatomate.com/assets/blog/how-to-automatically-create-and-post-tiktok-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-create-and-post-tiktok-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create and Post TikTok Videos using Zapier** \\
Learn how to set up an automated no-code workflow to generate and share TikTok videos using Zapier Tables, Buffer, and video automation.](https://creatomate.com/blog/how-to-automatically-create-and-post-tiktok-videos-using-zapier)

[![How to Create Many Images in Bulk using a Spreadsheet](https://creatomate.com/assets/blog/how-to-create-many-images-in-bulk-using-a-spreadsheet/image.svg)](https://creatomate.com/blog/how-to-create-many-images-in-bulk-using-a-spreadsheet)

[Getting started](https://creatomate.com/docs/tutorials/getting-started) [No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk)

[**How to Create Many Images in Bulk using a Spreadsheet** \\
In this image automation tutorial, you'll learn how to batch-create images using a simple spreadsheet or CSV file.](https://creatomate.com/blog/how-to-create-many-images-in-bulk-using-a-spreadsheet)

[![How To Create Personalized Videos At Scale](https://creatomate.com/assets/blog/how-to-create-personalized-videos-at-scale/image.svg)](https://creatomate.com/blog/how-to-create-personalized-videos-at-scale)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Personalization](https://creatomate.com/docs/tutorials/personalization)

[**How To Create Personalized Videos At Scale** \\
Learn how to automate personalized videos for your customers or leads (year-in-review, outreach, etc.) using a bulk generation spreadsheet or CSV file.](https://creatomate.com/blog/how-to-create-personalized-videos-at-scale)

[![How To Auto-Create Personalized Videos Using Zapier](https://creatomate.com/assets/blog/how-to-auto-create-personalized-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-auto-create-personalized-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Personalization](https://creatomate.com/docs/tutorials/personalization)

[**How To Auto-Create Personalized Videos Using Zapier** \\
In this no-code tutorial, you'll learn how to automatically generate personalized videos (year-in-review, etc.) using Zapier Tables and video automation.](https://creatomate.com/blog/how-to-auto-create-personalized-videos-using-zapier)

[![How To Create Videos From Google Spreadsheets](https://creatomate.com/assets/blog/how-to-create-videos-from-google-spreadsheets/image.svg)](https://creatomate.com/blog/how-to-create-videos-from-google-spreadsheets)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk)

[**How To Create Videos From Google Spreadsheets** \\
Learn how to turn Google Sheet data into videos for social media, advertising, personalization, and more using no-code video automation.](https://creatomate.com/blog/how-to-create-videos-from-google-spreadsheets)

[![How To Auto-Create Ecommerce Product Videos Using Zapier](https://creatomate.com/assets/blog/how-to-auto-create-e-commerce-product-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-auto-create-e-commerce-product-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How To Auto-Create Ecommerce Product Videos Using Zapier** \\
Learn how to automate ecommerce product videos and post them on social media using Zapier (Shopify, WooCommerce, and BigCommerce webshops).](https://creatomate.com/blog/how-to-auto-create-e-commerce-product-videos-using-zapier)

[![How To Create E-commerce Product Videos In Bulk](https://creatomate.com/assets/blog/how-to-create-e-commerce-product-videos-in-bulk/image.svg)](https://creatomate.com/blog/how-to-create-e-commerce-product-videos-in-bulk)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How To Create E-commerce Product Videos In Bulk** \\
Learn how to auto-generate social media videos, video ads, and product listing videos at scale for Shopify, WooCommerce, BigCommerce, and more.](https://creatomate.com/blog/how-to-create-e-commerce-product-videos-in-bulk)

[![How To Create Videos From Images Using Zapier](https://creatomate.com/assets/blog/how-to-create-videos-from-images-using-zapier/image.svg)](https://creatomate.com/blog/how-to-create-videos-from-images-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How To Create Videos From Images Using Zapier** \\
In this no-code tutorial, you'll learn how to convert images to videos using Zapier and Creatomate, which are automatically posted on social media.](https://creatomate.com/blog/how-to-create-videos-from-images-using-zapier)

[![How To Automatically Create Instagram Posts Using Zapier](https://creatomate.com/assets/blog/how-to-automatically-create-instagram-posts-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-create-instagram-posts-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How To Automatically Create Instagram Posts Using Zapier** \\
Learn how to set up an automated Zapier workflow to auto-generate and post Instagram videos and images using Airtable, SocialBee, and Creatomate.](https://creatomate.com/blog/how-to-automatically-create-instagram-posts-using-zapier)

[![How To Auto-Create Real Estate Listing Videos Using Zapier](https://creatomate.com/assets/blog/how-to-auto-create-real-estate-listing-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-auto-create-real-estate-listing-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How To Auto-Create Real Estate Listing Videos Using Zapier** \\
Learn how to automatically generate real estate videos from property listing data to share on social media using Zapier, Google Sheets, and Creatomate.](https://creatomate.com/blog/how-to-auto-create-real-estate-listing-videos-using-zapier)

[![How To Auto-Generate And Send Prospecting Videos Using Zapier](https://creatomate.com/assets/blog/how-to-auto-generate-and-send-prospecting-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-auto-generate-and-send-prospecting-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Personalization](https://creatomate.com/docs/tutorials/personalization)

[**How To Auto-Generate And Send Prospecting Videos Using Zapier** \\
Learn how to automate prospecting videos for personalized sales outreach and email them using Zapier and Creatomate.](https://creatomate.com/blog/how-to-auto-generate-and-send-prospecting-videos-using-zapier)

[![How To Create Prospecting Videos For Sales Outreach In Bulk](https://creatomate.com/assets/blog/how-to-create-prospecting-videos-for-sales-outreach-in-bulk/image.svg)](https://creatomate.com/blog/how-to-create-prospecting-videos-for-sales-outreach-in-bulk)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Personalization](https://creatomate.com/docs/tutorials/personalization)

[**How To Create Prospecting Videos For Sales Outreach In Bulk** \\
In this video automation tutorial, you'll learn how to generate personalized sales outreach videos at scale using a spreadsheet or CSV file.](https://creatomate.com/blog/how-to-create-prospecting-videos-for-sales-outreach-in-bulk)

[![Using ChatGPT's API to Auto-Create Social Media Videos by Code](https://creatomate.com/assets/blog/using-chatgpt-api-to-auto-create-social-media-videos-by-code/image.svg)](https://creatomate.com/blog/using-chatgpt-api-to-auto-create-social-media-videos-by-code)

[Code](https://creatomate.com/docs/tutorials/code) [Node.js](https://creatomate.com/docs/tutorials/node.js) [Social media](https://creatomate.com/docs/tutorials/social-media) [AI](https://creatomate.com/docs/tutorials/ai)

[**Using ChatGPT's API to Auto-Create Social Media Videos by Code** \\
Learn how to use GPT-3 and GPT-4 to auto-generate Instagram Reels & Stories, YouTube Shorts, and TikTok videos using the OpenAI API and Node.js, PHP, or Python.](https://creatomate.com/blog/using-chatgpt-api-to-auto-create-social-media-videos-by-code)

[![How to Bulk-Create Visual Content for Social Media](https://creatomate.com/assets/blog/how-to-bulk-create-visual-content-for-social-media/image.svg)](https://creatomate.com/blog/how-to-bulk-create-visual-content-for-social-media)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Bulk-Create Visual Content for Social Media** \\
Learn how to batch-create videos, images, and GIFs for Instagram, TikTok, YouTube, Twitter, and Facebook using a simple bulk generation spreadsheet.](https://creatomate.com/blog/how-to-bulk-create-visual-content-for-social-media)

[![How to Batch-Create Videos for Shorts, Stories, and Reels](https://creatomate.com/assets/blog/how-to-batch-create-videos-for-shorts-stories-and-reels/image.svg)](https://creatomate.com/blog/how-to-batch-create-videos-for-shorts-stories-and-reels)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Batch-Create Videos for Shorts, Stories, and Reels** \\
Learn how to bulk-generate short-form vertical videos (9:16) for Instagram, TikTok and YouTube using a simple video automation spreadsheet.](https://creatomate.com/blog/how-to-batch-create-videos-for-shorts-stories-and-reels)

[![How to Automatically Create Real Estate Listing Videos](https://creatomate.com/assets/blog/how-to-automatically-create-real-estate-listing-videos/image.svg)](https://creatomate.com/blog/how-to-automatically-create-real-estate-listing-videos)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Make](https://creatomate.com/docs/tutorials/make) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create Real Estate Listing Videos** \\
Learn how to automate real estate videos using a simple spreadsheet that turns property listings into short videos for social media.](https://creatomate.com/blog/how-to-automatically-create-real-estate-listing-videos)

[![How to Auto-Generate Social Media Videos from Customer Reviews](https://creatomate.com/assets/blog/how-to-auto-generate-social-media-videos-from-customer-reviews/image.svg)](https://creatomate.com/blog/how-to-auto-generate-social-media-videos-from-customer-reviews)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Make](https://creatomate.com/docs/tutorials/make) [Bulk](https://creatomate.com/docs/tutorials/bulk) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Auto-Generate Social Media Videos from Customer Reviews** \\
This tutorial shows how to turn reviews (Google My Business, Etsy, TrustPilot, G2, Yelp, etc.) into video shorts for Instagram, TikTok, Twitter, Facebook and more using video automation.](https://creatomate.com/blog/how-to-auto-generate-social-media-videos-from-customer-reviews)

[![How to Auto-Post Tweets as Instagram Videos](https://creatomate.com/assets/blog/how-to-auto-post-tweets-as-instagram-videos/image.svg)](https://creatomate.com/blog/how-to-auto-post-tweets-as-instagram-videos)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Make](https://creatomate.com/docs/tutorials/make) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Auto-Post Tweets as Instagram Videos** \\
Learn how to set up an automated workflow that turns Twitter posts into social media videos for Instagram using Make (Integromat) and Creatomate.](https://creatomate.com/blog/how-to-auto-post-tweets-as-instagram-videos)

[![How to Automatically Create Animated GIFs using Zapier](https://creatomate.com/assets/blog/how-to-automatically-create-animated-gifs-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-create-animated-gifs-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Personalization](https://creatomate.com/docs/tutorials/personalization)

[**How to Automatically Create Animated GIFs using Zapier** \\
This no-code tutorial shows how to automate GIF creation with Zapier and Creatomate to generate dynamic or personalized GIFs.](https://creatomate.com/blog/how-to-automatically-create-animated-gifs-using-zapier)

[![How to Create Videos with Airtable](https://creatomate.com/assets/blog/how-to-create-videos-with-airtable/image.svg)](https://creatomate.com/blog/how-to-create-videos-with-airtable)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk)

[**How to Create Videos with Airtable** \\
Learn how to set up a workflow with Airtable and Creatomate to automatically generate social media and other marketing videos from your data.](https://creatomate.com/blog/how-to-create-videos-with-airtable)

[![How to Automatically Trim Videos using Zapier](https://creatomate.com/assets/blog/how-to-automatically-trim-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-trim-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier)

[**How to Automatically Trim Videos using Zapier** \\
Learn how to set up an automated no-code workflow using Zapier and Creatomate to cut off the end of videos and leave the first 10 seconds.](https://creatomate.com/blog/how-to-automatically-trim-videos-using-zapier)

[![How to Create Video Slideshows using Zapier](https://creatomate.com/assets/blog/how-to-create-video-slideshows-using-zapier/image.svg)](https://creatomate.com/blog/how-to-create-video-slideshows-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier)

[**How to Create Video Slideshows using Zapier** \\
In this tutorial, you'll learn how to set up an automated no-code workflow to create slideshow videos from images using Zapier, Airtable, and Creatomate.](https://creatomate.com/blog/how-to-create-video-slideshows-using-zapier)

[![How to Automatically Merge Videos using Zapier](https://creatomate.com/assets/blog/how-to-automatically-merge-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-merge-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier)

[**How to Automatically Merge Videos using Zapier** \\
In this no-code tutorial, you'll learn how to combine multiple video clips into one by stitching them together using Zapier, Airtable, and Creatomate.](https://creatomate.com/blog/how-to-automatically-merge-videos-using-zapier)

[![Using Node.js to Generate Instagram, YouTube, or TikTok Videos](https://creatomate.com/assets/blog/use-nodejs-to-generate-instagram-youtube-or-tiktok-videos/image.svg)](https://creatomate.com/blog/use-nodejs-to-generate-instagram-youtube-or-tiktok-videos)

[Code](https://creatomate.com/docs/tutorials/code) [Node.js](https://creatomate.com/docs/tutorials/node.js) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**Using Node.js to Generate Instagram, YouTube, or TikTok Videos** \\
Learn how to use Node.js to programmatically create story videos for posting on social media, such as Instagram Stories, YouTube Shorts, or TikTok videos.](https://creatomate.com/blog/use-nodejs-to-generate-instagram-youtube-or-tiktok-videos)

[![How to Automatically Create and Post Social Media Videos with Zapier](https://creatomate.com/assets/blog/how-to-automatically-create-and-post-social-media-videos-with-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-create-and-post-social-media-videos-with-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Automatically Create and Post Social Media Videos with Zapier** \\
In this no-code tutorial, you'll learn how to automatically generate Twitter, Facebook, and YouTube videos using Airtable and Zapier.](https://creatomate.com/blog/how-to-automatically-create-and-post-social-media-videos-with-zapier)

[![How to Automate Video Creation with Pabbly](https://creatomate.com/assets/blog/how-to-automate-video-creation-with-pabbly/image.svg)](https://creatomate.com/blog/how-to-automate-video-creation-with-pabbly)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Social media](https://creatomate.com/docs/tutorials/social-media) [Getting started](https://creatomate.com/docs/tutorials/getting-started)

[**How to Automate Video Creation with Pabbly** \\
In this no-code tutorial, you will learn how to create videos using Pabbly, for example to automate social media video.](https://creatomate.com/blog/how-to-automate-video-creation-with-pabbly)

[![How to Create and Edit Video with PHP](https://creatomate.com/assets/blog/how-to-create-and-edit-video-with-php/image.svg)](https://creatomate.com/blog/how-to-create-and-edit-video-with-php)

[Getting started](https://creatomate.com/docs/tutorials/getting-started) [Code](https://creatomate.com/docs/tutorials/code)

[**How to Create and Edit Video with PHP** \\
This tutorial shows how to create and render dynamic video using PHP and the Laravel framework, but you can use any other PHP library as well.](https://creatomate.com/blog/how-to-create-and-edit-video-with-php)

[![How to Generate Marketing Videos using a Simple Form](https://creatomate.com/assets/blog/how-to-generate-marketing-videos-using-a-simple-form/image.svg)](https://creatomate.com/blog/how-to-generate-marketing-videos-using-a-simple-form)

[Getting started](https://creatomate.com/docs/tutorials/getting-started) [No-code](https://creatomate.com/docs/tutorials/no-code) [Bulk](https://creatomate.com/docs/tutorials/bulk)

[**How to Generate Marketing Videos using a Simple Form** \\
Learn how to make a form that allows users to enter text, upload images & videos, and then automatically creates a video based on the input.](https://creatomate.com/blog/how-to-generate-marketing-videos-using-a-simple-form)

[![How to Automatically Crop & Resize Videos using Zapier](https://creatomate.com/assets/blog/how-to-automatically-crop-resize-videos-using-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-crop-resize-videos-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier)

[**How to Automatically Crop & Resize Videos using Zapier** \\
Learn how to set up an automated no-code workflow to crop, resize, and blur the edges of videos using Zapier, Google Drive, and Creatomate.](https://creatomate.com/blog/how-to-automatically-crop-resize-videos-using-zapier)

[![How to Automatically Add Watermarks to Videos with Zapier](https://creatomate.com/assets/blog/how-to-automatically-add-watermarks-to-videos-with-zapier/image.svg)](https://creatomate.com/blog/how-to-automatically-add-watermarks-to-videos-with-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier)

[**How to Automatically Add Watermarks to Videos with Zapier** \\
Learn how to use Zapier and Creatomate to automatically watermark videos in a folder on Google Drive using no-code tools only.](https://creatomate.com/blog/how-to-automatically-add-watermarks-to-videos-with-zapier)

[![The Best Video Generation APIs Reviewed](https://creatomate.com/assets/blog/the-best-video-generation-apis/image.svg)](https://creatomate.com/blog/the-best-video-generation-apis)

[Code](https://creatomate.com/docs/tutorials/code)

[**The Best Video Generation APIs Reviewed** \\
Looking for the best API to create dynamic video? This list compares features and pricing for Creatomate, Shotstack, Moovly, Bannerbear, Placid, Plainly, Shakr, and more.](https://creatomate.com/blog/the-best-video-generation-apis)

[![Automate Creating Videos using Spreadsheets and Zapier](https://creatomate.com/assets/blog/automate-creating-videos-using-spreadsheets-and-zapier/image.svg)](https://creatomate.com/blog/automate-creating-videos-using-spreadsheets-and-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Bulk](https://creatomate.com/docs/tutorials/bulk)

[**Automate Creating Videos using Spreadsheets and Zapier** \\
Learn how to create videos in bulk using a spreadsheet, then automate any further actions with Zapier, such as posting to social media or sending personalized videos by email.](https://creatomate.com/blog/automate-creating-videos-using-spreadsheets-and-zapier)

[![How to Create Twitter Videos using Zapier and (Google) Forms](https://creatomate.com/assets/blog/how-to-create-twitter-videos-using-zapier-and-google-forms/image.svg)](https://creatomate.com/blog/how-to-create-twitter-videos-using-zapier-and-google-forms)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Create Twitter Videos using Zapier and (Google) Forms** \\
This tutorial shows how to create videos through the use of a form (similar to Google Forms or Typeform), which will then be automatically posted to Twitter via Zapier.](https://creatomate.com/blog/how-to-create-twitter-videos-using-zapier-and-google-forms)

[![How to Tweet a Video for New WordPress Posts using Zapier](https://creatomate.com/assets/blog/how-to-tweet-a-video-for-new-wordpress-posts-using-zapier/image.svg)](https://creatomate.com/blog/how-to-tweet-a-video-for-new-wordpress-posts-using-zapier)

[No-code](https://creatomate.com/docs/tutorials/no-code) [Zapier](https://creatomate.com/docs/tutorials/zapier) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**How to Tweet a Video for New WordPress Posts using Zapier** \\
This no-code tutorial shows how to automatically create and post a Twitter video every time a new post is published on WordPress using Zapier.](https://creatomate.com/blog/how-to-tweet-a-video-for-new-wordpress-posts-using-zapier)

[![Generate Text-to-Speech Video using Node.js and AWS Polly](https://creatomate.com/assets/blog/generate-text-to-speech-video-using-node.js-and-aws-polly/image.svg)](https://creatomate.com/blog/generate-text-to-speech-video-using-node.js-and-aws-polly)

[Code](https://creatomate.com/docs/tutorials/code) [Node.js](https://creatomate.com/docs/tutorials/node.js) [Social media](https://creatomate.com/docs/tutorials/social-media)

[**Generate Text-to-Speech Video using Node.js and AWS Polly** \\
This tutorial shows how to use code to generate voice over videos for YouTube, Instagram, TikTok, and other platforms.](https://creatomate.com/blog/generate-text-to-speech-video-using-node.js-and-aws-polly)