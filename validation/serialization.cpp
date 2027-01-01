#include "StdInc.h"
#include "serializer/CMemorySerializer.h"
#include "mapObjects/utopia_rules.h"
// Standalone test links only CMemorySerializer. Valid lengths never log a warning.
decltype(logGlobal) logGlobal{};
int main()
{
 using V=ESerializationVersion;
 int cases=0;
 for(auto version:{V::SPOILS_OF_WAR_173,V::ENHANCED_04,V::ENHANCED_06})
  for(int tier=-1;tier<4;++tier)
   for(int owner=-1;owner<8;++owner)
    for(int kind=0;kind<4;++kind)
    {
     CMemorySerializer stream;
     stream.oser.version=version;
     stream.iser.version=version;
     enhanced::Capture before{tier,owner,kind,98612345}, after;
     std::vector<std::pair<std::string,int>> initial{{"core:azureDragon",2},{"core:rustDragon",5}}, restored;
     int sentinel=173042,end=0;
     if(version==V::ENHANCED_04){
      // v0.4 writer stored only these two values
      stream.oser & before.tier;
      stream.oser & before.owner;
     }
     if(version==V::ENHANCED_06){
      before.saveFields(stream.oser);
      stream.oser & initial;
     }
     stream.oser & sentinel;
     after.saveFields(stream.iser);
     if(stream.iser.hasFeature(V::ENHANCED_06))
      stream.iser & restored;
     stream.iser & end;
     assert(end==sentinel);
     assert(after.owner==(version!=V::SPOILS_OF_WAR_173?owner:-1));
     assert(after.tier==(version!=V::SPOILS_OF_WAR_173?tier:-1));
     assert(after.kind==(version==V::ENHANCED_06?kind:(after.tier>=0?0:-1)));
     assert(after.seed==(version==V::ENHANCED_06?before.seed:0));
     assert(version==V::ENHANCED_06 ? restored==initial : restored.empty());
     ++cases;
    }
 std::cout<<"PASS: "<<cases<<" VCMI memory archive cases, 173001, 173002 and 173003\n";
}
