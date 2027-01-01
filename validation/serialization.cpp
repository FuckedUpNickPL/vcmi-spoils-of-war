#include "StdInc.h"
#include "serializer/CMemorySerializer.h"
#include "mapObjects/utopia_rules.h"
int main()
{
 using V=ESerializationVersion;
 for(auto version:{V::SPOILS_OF_WAR_173,V::ENHANCED_04})
  for(int tier=-1;tier<4;++tier)
   for(int owner=-1;owner<8;++owner)
   {
    CMemorySerializer stream;
    stream.oser.version=version;
    stream.iser.version=version;
    enhanced::Capture before{tier,owner}, after;
    int sentinel=173042, end=0;
    if(version==V::ENHANCED_04)
     before.saveFields(stream.oser);
    stream.oser & sentinel;
    after.saveFields(stream.iser);
    stream.iser & end;
    assert(end==sentinel);
    assert(after.owner==(version==V::ENHANCED_04?owner:-1));
    assert(after.tier==(version==V::ENHANCED_04?tier:-1));
   }
 std::cout<<"PASS: 90 VCMI memory archive cases, 173001 and 173002\n";
}
